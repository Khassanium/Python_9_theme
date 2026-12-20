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

    cases = config["cases"]
    if not cases:
        print("В задаче нет тест-кейсов.")
        return 1

    passed = 0
    for number, case in enumerate(cases, 1):
        function_name = case.get("function") or config["function"]
        try:
            function = getattr(solution, function_name)
        except AttributeError:
            print(f"Тест {number}: в решении нет функции {function_name}.")
            continue

        try:
            args = parse_args(case["input"])
            result = function(*args)
            if matches(result, case["output"]):
                print(f"Тест {number}: ок")
                passed += 1
            else:
                print(f"Тест {number}: провал")
                print(f"  функция: {function_name}")
                print(f"  вход: {case['input']}")
                print(f"  ожидалось: {case['output']}")
                print(f"  получено: {result!r}")
        except Exception as exc:
            print(f"Тест {number}: ошибка {type(exc).__name__}: {exc}")
            print(f"  функция: {function_name}")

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


def _docker_command(tmp, name, inner_command, memory_limit, time_limit):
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
        f"{memory_limit}m",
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
        str(time_limit),
        *inner_command,
    ]


def _run_container(tmp, name, inner_command, memory_limit, time_limit):
    command = _docker_command(tmp, name, inner_command, memory_limit, time_limit)
    try:
        process = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=time_limit + 5,
        )
    except FileNotFoundError:
        return None, {"status": "unavailable", "details": "Docker не установлен или не запущен."}
    except subprocess.TimeoutExpired:
        subprocess.run(["docker", "kill", name], capture_output=True)
        return None, {
            "status": "error",
            "details": f"Превышено время выполнения ({time_limit} с).",
        }
    return process, None


def _container_error(process, memory_limit, time_limit):
    if process.returncode == 124:
        return {
            "status": "error",
            "details": f"Превышено время выполнения ({time_limit} с).",
        }
    if process.returncode == 137:
        return {
            "status": "error",
            "details": f"Превышен лимит памяти ({memory_limit} МБ).",
        }
    if process.returncode == 125:
        return {"status": "unavailable", "details": "Проверка недоступна: Docker не запущен."}
    return None


def _run_cases(full_code, task):
    cases = list(
        task.cases.values("function_name", "input_data", "expected_output")
    )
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
                {
                    "function": case["function_name"] or task.function_name,
                    "input": case["input_data"],
                    "output": case["expected_output"],
                }
                for case in cases
            ],
        }
        Path(tmp, "cases.json").write_text(
            json.dumps(config, ensure_ascii=False), encoding="utf-8"
        )
        Path(tmp, "run_cases.py").write_text(CASE_RUNNER, encoding="utf-8")
        process, error = _run_container(
            tmp,
            name,
            ["python", "run_cases.py"],
            task.memory_limit,
            task.time_limit,
        )
        if error:
            return error

    output = (process.stdout + "\n" + process.stderr).strip()
    error = _container_error(process, task.memory_limit, task.time_limit)
    if error:
        return error
    if process.returncode == 0:
        return {"status": "ok", "details": "Все тесты пройдены."}
    return {"status": "fail", "details": output or "Проверка завершилась с ошибкой."}


def _run_unittest(full_code, task):
    test_code = task.test_code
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
            task.memory_limit,
            task.time_limit,
        )
        if error:
            return error

    output = (process.stdout + "\n" + process.stderr).strip()
    error = _container_error(process, task.memory_limit, task.time_limit)
    if error:
        return error
    if process.returncode == 0:
        # код не должен уметь «завершиться успешно» в обход тестов (например, exit())
        if re.search(r"^Ran \d+ tests? in ", output, re.M) and re.search(r"^OK", output, re.M):
            return {"status": "ok", "details": "Все тесты пройдены."}
        return {"status": "fail", "details": "Тесты не запустились: код завершил работу досрочно."}

    return {"status": "fail", "details": _parse_failure(output)}


def run_tests(student_codes, task):
    slot_count = task.code_template.count("{code}")
    if slot_count == 0:
        return {
            "status": "error",
            "details": "В задании неверно настроен шаблон: нет места {code} для кода студента.",
        }

    if isinstance(student_codes, str):
        student_codes = [student_codes]
    if len(student_codes) != slot_count:
        return {
            "status": "error",
            "details": "Количество фрагментов кода не совпадает с шаблоном задания.",
        }

    for number, student_code in enumerate(student_codes, 1):
        restriction = _restriction_error(student_code)
        if restriction:
            if slot_count > 1:
                restriction = f"Фрагмент {number}: {restriction}"
            return {"status": "error", "details": restriction}

    full_code = task.build_code(student_codes)
    if task.test_mode == task.MODE_CASES:
        return _run_cases(full_code, task)
    return _run_unittest(full_code, task)
