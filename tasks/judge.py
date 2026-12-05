import ast
import re
import subprocess
import tempfile
import uuid
from pathlib import Path

from django.conf import settings


def _restriction_error(code):
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return f"Синтаксическая ошибка в строке {exc.lineno}: {exc.msg}"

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


def run_tests(code, test_code):
    restriction = _restriction_error(code)
    if restriction:
        return {"status": "error", "details": restriction}

    name = f"judge_{uuid.uuid4().hex[:12]}"
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "solution.py").write_text(code, encoding="utf-8")
        Path(tmp, "test_solution.py").write_text(test_code, encoding="utf-8")

        command = [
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
            "python",
            "-m",
            "unittest",
            "-v",
            "test_solution",
        ]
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
            return {"status": "unavailable", "details": "Docker не установлен или не запущен."}
        except subprocess.TimeoutExpired:
            subprocess.run(["docker", "kill", name], capture_output=True)
            return {"status": "error", "details": f"Превышено время выполнения ({settings.JUDGE_TIMEOUT} с)."}

    output = (process.stdout + "\n" + process.stderr).strip()

    if process.returncode == 0:
        # код не должен уметь «завершиться успешно» в обход тестов (например, exit())
        if re.search(r"^Ran \d+ tests? in ", output, re.M) and re.search(r"^OK", output, re.M):
            return {"status": "ok", "details": "Все тесты пройдены."}
        return {"status": "fail", "details": "Тесты не запустились: код завершил работу досрочно."}

    if process.returncode == 124:
        return {"status": "error", "details": f"Превышено время выполнения ({settings.JUDGE_TIMEOUT} с)."}
    if process.returncode == 137:
        return {"status": "error", "details": f"Превышен лимит памяти ({settings.JUDGE_MEMORY})."}
    if process.returncode == 125:
        return {"status": "unavailable", "details": "Проверка недоступна: Docker не запущен."}

    return {"status": "fail", "details": _parse_failure(output)}
