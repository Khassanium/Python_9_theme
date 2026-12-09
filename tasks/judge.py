import ast
import json
import os
import re
import subprocess
import tempfile
import textwrap
import uuid
from pathlib import Path

from django.conf import settings


CASE_RUNNER = '''\
import ast
import json
import math


def parse_args(text):
    text = text.strip()
    if not text:
        return ()
    try:
        value = ast.literal_eval(text)
    except (SyntaxError, ValueError):
        value = eval(text, {"__builtins__": {}, "math": math}, {})
    return value if isinstance(value, tuple) else (value,)


def matches(result, expected_text):
    expected_text = expected_text.strip()
    if isinstance(result, (int, float)) and not isinstance(result, bool):
        try:
            return math.isclose(
                float(result), float(expected_text), rel_tol=1e-9, abs_tol=1e-6
            )
        except ValueError:
            return False
    return str(result).strip() == expected_text


def main():
    with open("cases.json", encoding="utf-8") as file:
        config = json.load(file)

    try:
        import solution
    except Exception as exc:
        print(f"Не удалось загрузить решение: {type(exc).__name__}: {exc}")
        return 1

    try:
        function = getattr(solution, config["function"])
    except AttributeError:
        print(f"В решении нет функции {config['function']}.")
        return 1

    cases = config["cases"]
    if not cases:
        print("В задаче нет тест-кейсов.")
        return 1

    passed = 0
    for number, case in enumerate(cases, 1):
        try:
            args = parse_args(case["input"])
            result = function(*args)
            if matches(result, case["output"]):
                print(f"Тест {number}: ок")
                passed += 1
            else:
                print(f"Тест {number}: провал")
                print(f"  вход: {case['input']}")
                print(f"  ожидалось: {case['output']}")
                print(f"  получено: {result!r}")
        except Exception as exc:
            print(f"Тест {number}: ошибка {type(exc).__name__}: {exc}")

    print(f"Пройдено {passed} из {len(cases)}.")
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    raise SystemExit(main())
'''


def _restriction_error(code):
    # Код студента может быть фрагментом тела функции (с отступами и return),
    # поэтому оборачиваем его в служебную функцию перед разбором.
    source = "def __student__():\n" + textwrap.indent(code, "    ")
    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        line = max((exc.lineno or 1) - 1, 1)
        return f"Синтаксическая ошибка в строке {line}: {exc.msg}"

    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            return "В этой задаче нельзя использовать импорты."
    return None


def _parse_failure(output):
    failed = []
    error_types = []
    for line in output.splitlines():
        if line.startswith(("FAIL: ", "ERROR: ")):
            failed.append(line.split(": ", 1)[1].split(" ", 1)[0].rsplit(".", 1)[-1])
        else:
            head = line.split(":", 1)[0]
            if head.endswith(("Error", "Exception")) and head not in error_types:
                error_types.append(head)

    details = ""
    if failed:
        details = "Не пройдены тесты: " + ", ".join(failed) + "."
    if error_types:
        details += ("\n" if details else "") + "Ошибка: " + ", ".join(error_types) + "."
    return details or "Проверка завершилась с ошибкой."


def _docker_command(tmp, name, inner_command):
    return [
        "docker",
        "run",
        "--rm",
        "--name",
        name,
        "--network",
        "none",
        "--cap-drop",
        "ALL",
        "--security-opt",
        "no-new-privileges",
        "--user",
        "65534:65534",
        "--memory",
        settings.JUDGE_MEMORY,
        "--cpus",
        "1",
        "--pids-limit",
        "64",
        "--read-only",
        "--tmpfs",
        "/tmp",
        "-e",
        "PYTHONDONTWRITEBYTECODE=1",
        "--mount",
        f"type=bind,source={tmp},target=/work,readonly",
        "-w",
        "/work",
        settings.JUDGE_IMAGE,
        "timeout",
        str(settings.JUDGE_TIMEOUT),
        *inner_command,
    ]


def _run_container(tmp, name, inner_command):
    command = _docker_command(tmp, name, inner_command)
    try:
        process = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=settings.JUDGE_TIMEOUT + 5,
        )
    except FileNotFoundError:
        return None, {"status": "unavailable", "details": "Docker не установлен или не запущен."}
    except subprocess.TimeoutExpired:
        subprocess.run(["docker", "kill", name], capture_output=True)
        return None, {
            "status": "error",
            "details": f"Превышено время выполнения ({settings.JUDGE_TIMEOUT} с).",
        }
    return process, None


def _container_error(process):
    if process.returncode == 124:
        return {
            "status": "error",
            "details": f"Превышено время выполнения ({settings.JUDGE_TIMEOUT} с).",
        }
    if process.returncode == 137:
        return {
            "status": "error",
            "details": f"Превышен лимит памяти ({settings.JUDGE_MEMORY}).",
        }
    if process.returncode == 125:
        return {"status": "unavailable", "details": "Проверка недоступна: Docker не запущен."}
    return None


def _run_cases(full_code, task):
    cases = list(task.cases.values("input_data", "expected_output"))
    if not cases:
        return {"status": "error", "details": "В задаче нет тест-кейсов."}

    name = f"judge_{uuid.uuid4().hex[:12]}"
    with tempfile.TemporaryDirectory() as tmp:
        # контейнер работает от пользователя nobody — ему нужно право читать папку
        os.chmod(tmp, 0o755)
        Path(tmp, "solution.py").write_text(full_code, encoding="utf-8")
        config = {
            "function": task.function_name,
            "cases": [
                {"input": case["input_data"], "output": case["expected_output"]}
                for case in cases
            ],
        }
        Path(tmp, "cases.json").write_text(
            json.dumps(config, ensure_ascii=False), encoding="utf-8"
        )
        Path(tmp, "run_cases.py").write_text(CASE_RUNNER, encoding="utf-8")
        process, error = _run_container(tmp, name, ["python", "run_cases.py"])
        if error:
            return error

    output = (process.stdout + "\n" + process.stderr).strip()
    error = _container_error(process)
    if error:
        return error
    if process.returncode == 0:
        return {"status": "ok", "details": "Все тесты пройдены."}
    return {"status": "fail", "details": output or "Проверка завершилась с ошибкой."}


def _run_unittest(full_code, test_code):
    if not test_code.strip():
        return {"status": "error", "details": "В задаче нет unittest-тестов."}

    name = f"judge_{uuid.uuid4().hex[:12]}"
    with tempfile.TemporaryDirectory() as tmp:
        # контейнер работает от пользователя nobody — ему нужно право читать папку
        os.chmod(tmp, 0o755)
        Path(tmp, "solution.py").write_text(full_code, encoding="utf-8")
        Path(tmp, "test_solution.py").write_text(test_code, encoding="utf-8")
        process, error = _run_container(
            tmp,
            name,
            ["python", "-m", "unittest", "-v", "test_solution"],
        )
        if error:
            return error

    output = (process.stdout + "\n" + process.stderr).strip()
    error = _container_error(process)
    if error:
        return error
    if process.returncode == 0:
        # код не должен уметь «завершиться успешно» в обход тестов (например, exit())
        if re.search(r"^Ran \d+ tests? in ", output, re.M) and re.search(r"^OK", output, re.M):
            return {"status": "ok", "details": "Все тесты пройдены."}
        return {"status": "fail", "details": "Тесты не запустились: код завершил работу досрочно."}

    return {"status": "fail", "details": _parse_failure(output)}


def run_tests(student_code, task):
    if "{code}" not in task.code_template:
        return {
            "status": "error",
            "details": "В задании неверно настроен шаблон: нет места {code} для кода студента.",
        }

    restriction = _restriction_error(student_code)
    if restriction:
        return {"status": "error", "details": restriction}

    full_code = task.build_code(student_code)
    if task.test_mode == task.MODE_CASES:
        return _run_cases(full_code, task)
    return _run_unittest(full_code, task.test_code)
