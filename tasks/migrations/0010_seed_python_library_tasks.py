from textwrap import dedent

from django.db import migrations


def block(text):
    return dedent(text).strip("\n")


PLOT_STARTER = (
    "    fig, ax = plt.subplots()\n"
    "    # добавьте график\n"
    "    return fig, ax"
)

SUBPLOTS_STARTER = (
    "    fig, axes = plt.subplots(1, 2)\n"
    "    # добавьте два графика\n"
    "    return fig, axes"
)


PYTHON_TASKS = [
    {
        "title": "Сумма двух чисел",
        "description": block(
            """
            Уровень: простой.

            Напиши функцию solve(a, b), которая возвращает сумму двух чисел.
            """
        ),
        "code_template": "def solve(a, b):\n{code}",
        "starter_code": "    pass",
        "function_name": "solve",
        "cases": [
            ("2, 3", "5"),
            ("-5, 10", "5"),
            ("0, 0", "0"),
            ("1.5, 2.5", "4.0"),
        ],
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Чётное число",
        "description": block(
            """
            Уровень: простой.

            Напиши функцию solve(n), которая возвращает True, если число n чётное,
            и False в противном случае. Ноль считается чётным числом.
            """
        ),
        "code_template": "def solve(n):\n{code}",
        "starter_code": "    pass",
        "function_name": "solve",
        "cases": [
            ("4", "True"),
            ("7", "False"),
            ("0", "True"),
            ("-2", "True"),
        ],
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Максимум из трёх чисел",
        "description": block(
            """
            Уровень: простой.

            Напиши функцию solve(a, b, c), которая возвращает наибольшее из трёх чисел.
            """
        ),
        "code_template": "def solve(a, b, c):\n{code}",
        "starter_code": "    pass",
        "function_name": "solve",
        "cases": [
            ("1, 2, 3", "3"),
            ("7, 3, 5", "7"),
            ("-1, -5, -3", "-1"),
            ("4, 4, 4", "4"),
        ],
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Подсчёт гласных",
        "description": block(
            """
            Уровень: простой.

            Напиши функцию solve(text), которая считает количество русских гласных букв
            в строке. Гласные: а, е, ё, и, о, у, ы, э, ю, я. Регистр букв не важен.
            """
        ),
        "code_template": "def solve(text):\n{code}",
        "starter_code": "    pass",
        "function_name": "solve",
        "cases": [
            ('"Привет"', "2"),
            ('"Ёжик"', "2"),
            ('"Python"', "0"),
            ('"Абрикос"', "3"),
        ],
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Факториал",
        "description": block(
            """
            Уровень: средний.

            Напиши функцию solve(n), которая возвращает факториал неотрицательного
            целого числа n. Напоминание: 0! = 1, 5! = 1 * 2 * 3 * 4 * 5.
            """
        ),
        "code_template": "def solve(n):\n{code}",
        "starter_code": "    pass",
        "function_name": "solve",
        "cases": [
            ("0", "1"),
            ("1", "1"),
            ("5", "120"),
            ("7", "5040"),
        ],
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Палиндром",
        "description": block(
            """
            Уровень: средний.

            Напиши функцию solve(text), которая возвращает True, если строка читается
            одинаково в обе стороны. Пробелы и регистр букв не учитываются.
            Например, «А роза упала на лапу Азора» — палиндром.
            """
        ),
        "code_template": "def solve(text):\n{code}",
        "starter_code": "    pass",
        "function_name": "solve",
        "cases": [
            ('"А роза упала на лапу Азора"', "True"),
            ('"hello"', "False"),
            ('""', "True"),
            ('"12321"', "True"),
            ('"Анна"', "True"),
        ],
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Сумма цифр числа",
        "description": block(
            """
            Уровень: средний.

            Напиши функцию solve(n), которая возвращает сумму цифр
            неотрицательного целого числа n. Например, для 1234 ответ равен 10.
            """
        ),
        "code_template": "def solve(n):\n{code}",
        "starter_code": "    pass",
        "function_name": "solve",
        "cases": [
            ("1234", "10"),
            ("0", "0"),
            ("9999", "36"),
            ("507", "12"),
        ],
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Уникальные элементы в исходном порядке",
        "description": block(
            """
            Уровень: средний.

            Напиши функцию solve(items), которая возвращает список уникальных элементов
            в том порядке, в котором они впервые встречаются. Например, из
            [1, 2, 2, 3, 1] должен получиться [1, 2, 3].
            """
        ),
        "code_template": "def solve(items):\n{code}",
        "starter_code": "    pass",
        "function_name": "solve",
        "cases": [
            ("[1, 2, 2, 3, 1]", "[1, 2, 3]"),
            ('["a", "b", "a", "c"]', "['a', 'b', 'c']"),
            ("[]", "[]"),
            ("[5, 5, 5]", "[5]"),
        ],
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Простое число",
        "description": block(
            """
            Уровень: средний.

            Напиши функцию solve(n), которая возвращает True, если n — простое число,
            и False в противном случае. Простое число больше 1 и делится только
            на 1 и на себя.
            """
        ),
        "code_template": "def solve(n):\n{code}",
        "starter_code": "    pass",
        "function_name": "solve",
        "cases": [
            ("2", "True"),
            ("3", "True"),
            ("4", "False"),
            ("1", "False"),
            ("17", "True"),
            ("97", "True"),
            ("100", "False"),
        ],
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Сбалансированные скобки",
        "description": block(
            """
            Уровень: сложный.

            Напиши функцию solve(text), которая проверяет, правильно ли расставлены
            скобки трёх видов: (), [] и {}. Скобки считаются правильными, если каждой
            открывающей соответствует закрывающая того же вида в правильном порядке.
            """
        ),
        "code_template": "def solve(text):\n{code}",
        "starter_code": "    pass",
        "function_name": "solve",
        "cases": [
            ('"()[]{}"', "True"),
            ('"{[()]}"', "True"),
            ('"([)]"', "False"),
            ('"((("', "False"),
            ('""', "True"),
            ('"a(b)[c]{d}"', "True"),
        ],
        "memory_limit": 128,
        "time_limit": 5,
    },
]


PANDAS_TASKS = [
    {
        "title": "Средний балл",
        "description": block(
            """
            Уровень: простой. Библиотека: pandas.

            В функцию answer(df) передаётся DataFrame с колонками student и score.
            Верни средний балл по всем студентам, округлённый до двух знаков.
            Обёртка solve сама создаст DataFrame из списка словарей и вернёт число.
            """
        ),
        "code_template": block(
            """
            import pandas as pd

            def answer(df):
            {code}

            def solve(rows):
                return round(float(answer(pd.DataFrame(rows))), 2)
            """
        ),
        "starter_code": "    return 0",
        "function_name": "solve",
        "cases": [
            (
                '[{"student": "Анна", "score": 5}, {"student": "Борис", "score": 4}, {"student": "Вера", "score": 3}]',
                "4.0",
            ),
            (
                '[{"student": "Анна", "score": 2}, {"student": "Борис", "score": 5}, {"student": "Вера", "score": 5}, {"student": "Глеб", "score": 4}]',
                "4.0",
            ),
            ('[{"student": "Анна", "score": 3}]', "3.0"),
            (
                '[{"student": "Анна", "score": 4}, {"student": "Борис", "score": 4}, {"student": "Вера", "score": 5}]',
                "4.33",
            ),
        ],
        "memory_limit": 256,
        "time_limit": 8,
    },
    {
        "title": "Дорогие товары",
        "description": block(
            """
            Уровень: простой. Библиотека: pandas.

            В answer(df) передаётся DataFrame с колонками name и price.
            Верни только строки, где price строго больше 100, в исходном порядке.
            Обёртка solve вернёт список словарей с колонками name и price.
            """
        ),
        "code_template": block(
            """
            import pandas as pd

            def answer(df):
            {code}

            def solve(rows):
                result = answer(pd.DataFrame(rows))
                return result[["name", "price"]].to_dict("records")
            """
        ),
        "starter_code": "    return df",
        "function_name": "solve",
        "cases": [
            (
                '[{"name": "A", "price": 100}, {"name": "B", "price": 150}, {"name": "C", "price": 99}, {"name": "D", "price": 101}]',
                "[{'name': 'B', 'price': 150}, {'name': 'D', 'price': 101}]",
            ),
            (
                '[{"name": "A", "price": 50}, {"name": "B", "price": 100}]',
                "[]",
            ),
            (
                '[{"name": "Ноутбук", "price": 50000}]',
                "[{'name': 'Ноутбук', 'price': 50000}]",
            ),
        ],
        "memory_limit": 256,
        "time_limit": 8,
    },
    {
        "title": "Пропуски по колонкам",
        "description": block(
            """
            Уровень: простой. Библиотека: pandas.

            В answer(df) передаётся DataFrame. Верни количество пропусков (NaN/None)
            в каждой колонке: словарь или Series вида {название_колонки: количество}.
            Обёртка solve преобразует результат в словарь с целыми числами.
            """
        ),
        "code_template": block(
            """
            import pandas as pd

            def answer(df):
            {code}

            def solve(rows):
                result = answer(pd.DataFrame(rows))
                return {key: int(value) for key, value in result.items()}
            """
        ),
        "starter_code": "    return df.isna().sum().to_dict()",
        "function_name": "solve",
        "cases": [
            (
                '[{"a": 1, "b": None}, {"a": None, "b": 2}, {"a": 3, "b": None}]',
                "{'a': 1, 'b': 2}",
            ),
            (
                '[{"a": 1, "b": 2}, {"a": 3, "b": 4}]',
                "{'a': 0, 'b': 0}",
            ),
            (
                '[{"city": "Москва"}, {"city": None}, {"city": None}]',
                "{'city': 2}",
            ),
        ],
        "memory_limit": 256,
        "time_limit": 8,
    },
    {
        "title": "Заполнение пропусков",
        "description": block(
            """
            Уровень: простой. Библиотека: pandas.

            В answer(df) передаётся DataFrame с колонкой score, где могут быть пропуски.
            Верни колонку score (Series), заменив пропуски на 0.
            Обёртка solve вернёт список целых чисел.
            """
        ),
        "code_template": block(
            """
            import pandas as pd

            def answer(df):
            {code}

            def solve(rows):
                return [int(value) for value in answer(pd.DataFrame(rows))]
            """
        ),
        "starter_code": '    return df["score"]',
        "function_name": "solve",
        "cases": [
            (
                '[{"score": 5}, {"score": None}, {"score": 3}]',
                "[5, 0, 3]",
            ),
            ('[{"score": None}]', "[0]"),
            ('[{"score": 10}, {"score": 0}]', "[10, 0]"),
        ],
        "memory_limit": 256,
        "time_limit": 8,
    },
    {
        "title": "Сортировка таблицы",
        "description": block(
            """
            Уровень: средний. Библиотека: pandas.

            В answer(df) передаётся DataFrame с колонками name и age.
            Отсортируй строки по возрасту по убыванию, а при одинаковом возрасте —
            по имени по возрастанию. Верни DataFrame.
            Обёртка solve вернёт список словарей с колонками name и age.
            """
        ),
        "code_template": block(
            """
            import pandas as pd

            def answer(df):
            {code}

            def solve(rows):
                result = answer(pd.DataFrame(rows))
                return result[["name", "age"]].to_dict("records")
            """
        ),
        "starter_code": '    return df.sort_values("age", ascending=False)',
        "function_name": "solve",
        "cases": [
            (
                '[{"name": "Анна", "age": 20}, {"name": "Борис", "age": 25}, {"name": "Вера", "age": 20}]',
                "[{'name': 'Борис', 'age': 25}, {'name': 'Анна', 'age': 20}, {'name': 'Вера', 'age': 20}]",
            ),
            (
                '[{"name": "Олег", "age": 30}, {"name": "Мария", "age": 30}]',
                "[{'name': 'Мария', 'age': 30}, {'name': 'Олег', 'age': 30}]",
            ),
            (
                '[{"name": "Иван", "age": 18}]',
                "[{'name': 'Иван', 'age': 18}]",
            ),
        ],
        "memory_limit": 256,
        "time_limit": 8,
    },
    {
        "title": "Сумма зарплат по отделам",
        "description": block(
            """
            Уровень: средний. Библиотека: pandas.

            В answer(df) передаётся DataFrame с колонками department, employee и salary.
            Посчитай общую зарплату в каждом отделе и верни DataFrame с колонками
            department и salary. Отсортируй по сумме по убыванию, а при равенстве сумм —
            по названию отдела по возрастанию.
            """
        ),
        "code_template": block(
            """
            import pandas as pd

            def answer(df):
            {code}

            def solve(rows):
                result = answer(pd.DataFrame(rows))
                return result[["department", "salary"]].to_dict("records")
            """
        ),
        "starter_code": '    return df.groupby("department", as_index=False)["salary"].sum()',
        "function_name": "solve",
        "cases": [
            (
                '[{"department": "IT", "employee": "Анна", "salary": 100}, {"department": "HR", "employee": "Борис", "salary": 80}, {"department": "IT", "employee": "Вера", "salary": 50}, {"department": "HR", "employee": "Глеб", "salary": 70}]',
                "[{'department': 'HR', 'salary': 150}, {'department': 'IT', 'salary': 150}]",
            ),
            (
                '[{"department": "A", "employee": "Иван", "salary": 10}, {"department": "B", "employee": "Пётр", "salary": 30}, {"department": "A", "employee": "Ольга", "salary": 20}]',
                "[{'department': 'A', 'salary': 30}, {'department': 'B', 'salary': 30}]",
            ),
            (
                '[{"department": "Продажи", "employee": "Мария", "salary": 120}]',
                "[{'department': 'Продажи', 'salary': 120}]",
            ),
        ],
        "memory_limit": 256,
        "time_limit": 8,
    },
    {
        "title": "Объединение заказов и пользователей",
        "description": block(
            """
            Уровень: сложный. Библиотека: pandas.

            В answer(orders, users) передаются два DataFrame.
            orders: колонки user_id и amount. users: колонки id и name.
            Оставь только заказы, для которых есть пользователь, и верни DataFrame
            с колонками name и amount в порядке исходных заказов.
            Обёртка solve сама создаст оба DataFrame и вернёт список словарей.
            """
        ),
        "code_template": block(
            """
            import pandas as pd

            def answer(orders, users):
            {code}

            def solve(order_rows, user_rows):
                result = answer(pd.DataFrame(order_rows), pd.DataFrame(user_rows))
                return result[["name", "amount"]].to_dict("records")
            """
        ),
        "starter_code": "    return orders",
        "function_name": "solve",
        "cases": [
            (
                '[{"user_id": 1, "amount": 100}, {"user_id": 2, "amount": 50}, {"user_id": 3, "amount": 70}], '
                '[{"id": 1, "name": "Анна"}, {"id": 2, "name": "Борис"}]',
                "[{'name': 'Анна', 'amount': 100}, {'name': 'Борис', 'amount': 50}]",
            ),
            (
                '[{"user_id": 2, "amount": 30}, {"user_id": 1, "amount": 40}], '
                '[{"id": 1, "name": "Анна"}, {"id": 2, "name": "Борис"}]',
                "[{'name': 'Борис', 'amount': 30}, {'name': 'Анна', 'amount': 40}]",
            ),
            (
                '[{"user_id": 5, "amount": 10}], '
                '[{"id": 1, "name": "Анна"}]',
                "[]",
            ),
        ],
        "memory_limit": 256,
        "time_limit": 10,
    },
    {
        "title": "Средний балл по предметам",
        "description": block(
            """
            Уровень: сложный. Библиотека: pandas.

            В answer(df) передаётся DataFrame с колонками student, subject, score.
            Построй сводную таблицу: строки — студенты, столбцы — предметы,
            значения — средний балл по предмету. Пропуски заполни нулём.
            Верни DataFrame.
            """
        ),
        "code_template": block(
            """
            import pandas as pd

            def answer(df):
            {code}

            def solve(rows):
                result = answer(pd.DataFrame(rows))
                return result.reset_index().to_dict("records")
            """
        ),
        "starter_code": "    return df",
        "function_name": "solve",
        "cases": [
            (
                '[{"student": "Анна", "subject": "math", "score": 5}, {"student": "Анна", "subject": "math", "score": 4}, {"student": "Анна", "subject": "physics", "score": 5}, {"student": "Борис", "subject": "math", "score": 3}, {"student": "Борис", "subject": "physics", "score": 4}, {"student": "Борис", "subject": "physics", "score": 2}]',
                "[{'student': 'Анна', 'math': 4.5, 'physics': 5.0}, {'student': 'Борис', 'math': 3.0, 'physics': 3.0}]",
            ),
            (
                '[{"student": "Анна", "subject": "math", "score": 5}, {"student": "Борис", "subject": "physics", "score": 4}]',
                "[{'student': 'Анна', 'math': 5.0, 'physics': 0.0}, {'student': 'Борис', 'math': 0.0, 'physics': 4.0}]",
            ),
        ],
        "memory_limit": 256,
        "time_limit": 10,
    },
    {
        "title": "Домены из email",
        "description": block(
            """
            Уровень: средний. Библиотека: pandas.

            В answer(df) передаётся DataFrame с колонкой email.
            Верни колонку (Series) с доменами: частью адреса после символа @.
            Обёртка solve вернёт список строк.
            """
        ),
        "code_template": block(
            """
            import pandas as pd

            def answer(df):
            {code}

            def solve(rows):
                return [str(value) for value in answer(pd.DataFrame(rows))]
            """
        ),
        "starter_code": '    return df["email"]',
        "function_name": "solve",
        "cases": [
            (
                '[{"email": "a@mail.ru"}, {"email": "b@example.com"}, {"email": "c@mail.ru"}]',
                "['mail.ru', 'example.com', 'mail.ru']",
            ),
            (
                '[{"email": "student@school.ru"}]',
                "['school.ru']",
            ),
        ],
        "memory_limit": 256,
        "time_limit": 8,
    },
    {
        "title": "Доля зарплаты внутри отдела",
        "description": block(
            """
            Уровень: сложный. Библиотека: pandas.

            В answer(df) передаётся DataFrame с колонками manager, employee и salary.
            Добавь колонку share — долю зарплаты сотрудника от общей суммы зарплат
            его менеджера. Долю округли до двух знаков после запятой.
            Верни DataFrame с колонками manager, employee и share.
            """
        ),
        "code_template": block(
            """
            import pandas as pd

            def answer(df):
            {code}

            def solve(rows):
                result = answer(pd.DataFrame(rows))
                return result[["manager", "employee", "share"]].to_dict("records")
            """
        ),
        "starter_code": '    df["share"] = 0\n    return df',
        "function_name": "solve",
        "cases": [
            (
                '[{"manager": "A", "employee": "Иван", "salary": 100}, {"manager": "A", "employee": "Пётр", "salary": 300}, {"manager": "B", "employee": "Ольга", "salary": 200}, {"manager": "B", "employee": "Игорь", "salary": 200}]',
                "[{'manager': 'A', 'employee': 'Иван', 'share': 0.25}, {'manager': 'A', 'employee': 'Пётр', 'share': 0.75}, {'manager': 'B', 'employee': 'Ольга', 'share': 0.5}, {'manager': 'B', 'employee': 'Игорь', 'share': 0.5}]",
            ),
            (
                '[{"manager": "A", "employee": "Иван", "salary": 100}, {"manager": "A", "employee": "Пётр", "salary": 200}, {"manager": "A", "employee": "Ольга", "salary": 300}]',
                "[{'manager': 'A', 'employee': 'Иван', 'share': 0.17}, {'manager': 'A', 'employee': 'Пётр', 'share': 0.33}, {'manager': 'A', 'employee': 'Ольга', 'share': 0.5}]",
            ),
        ],
        "memory_limit": 256,
        "time_limit": 10,
    },
]


MATPLOTLIB_TASKS = [
    {
        "title": "Линейный график",
        "description": block(
            """
            Уровень: простой. Библиотека: matplotlib.

            Напиши функцию build_plot(values), которая строит линейный график
            по списку values. Добавь заголовок «Динамика», подпись оси X «День»
            и подпись оси Y «Значение». Верни кортеж (fig, ax).
            """
        ),
        "code_template": block(
            """
            import matplotlib.pyplot as plt

            def build_plot(values):
            {code}
            """
        ),
        "starter_code": PLOT_STARTER,
        "test_code": block(
            """
            import unittest
            import matplotlib.pyplot as plt
            from solution import build_plot


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_line(self):
                    fig, ax = build_plot([1, 2, 3, 4])
                    self.assertEqual(len(ax.lines), 1)
                    self.assertEqual(list(ax.lines[0].get_ydata()), [1, 2, 3, 4])
                    self.assertEqual(ax.get_title(), "Динамика")
                    self.assertEqual(ax.get_xlabel(), "День")
                    self.assertEqual(ax.get_ylabel(), "Значение")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Столбчатая диаграмма",
        "description": block(
            """
            Уровень: простой. Библиотека: matplotlib.

            Напиши функцию build_plot(categories, values), которая строит столбчатую
            диаграмму по категориям. Добавь заголовок «Продажи» и подпись оси Y
            «Количество». Верни кортеж (fig, ax).
            """
        ),
        "code_template": block(
            """
            import matplotlib.pyplot as plt

            def build_plot(categories, values):
            {code}
            """
        ),
        "starter_code": PLOT_STARTER,
        "test_code": block(
            """
            import unittest
            import matplotlib.pyplot as plt
            from solution import build_plot


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_bars(self):
                    fig, ax = build_plot(["A", "B", "C"], [10, 20, 15])
                    self.assertEqual([p.get_height() for p in ax.patches], [10, 20, 15])
                    self.assertEqual(
                        [t.get_text() for t in ax.get_xticklabels()], ["A", "B", "C"]
                    )
                    self.assertEqual(ax.get_title(), "Продажи")
                    self.assertEqual(ax.get_ylabel(), "Количество")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Круговая диаграмма",
        "description": block(
            """
            Уровень: простой. Библиотека: matplotlib.

            Напиши функцию build_plot(data), где data — словарь {подпись: значение}.
            Построй круговую диаграмму с подписями из ключей и заголовком «Доли».
            Верни кортеж (fig, ax).
            """
        ),
        "code_template": block(
            """
            import matplotlib.pyplot as plt

            def build_plot(data):
            {code}
            """
        ),
        "starter_code": PLOT_STARTER,
        "test_code": block(
            """
            import unittest
            import matplotlib.pyplot as plt
            from solution import build_plot


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_pie(self):
                    data = {"A": 50, "B": 30, "C": 20}
                    fig, ax = build_plot(data)
                    self.assertEqual(len(ax.patches), 3)
                    texts = [text.get_text() for text in ax.texts]
                    for label in data:
                        self.assertIn(label, texts)
                    self.assertEqual(ax.get_title(), "Доли")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Настройка осей",
        "description": block(
            """
            Уровень: средний. Библиотека: matplotlib.

            Напиши функцию build_plot(values), которая строит линейный график,
            задаёт заголовок «Температура», подписи осей «Час» и «Градусы»,
            а также пределы осей: X от 0 до 5, Y от -10 до 30.
            Верни кортеж (fig, ax).
            """
        ),
        "code_template": block(
            """
            import matplotlib.pyplot as plt

            def build_plot(values):
            {code}
            """
        ),
        "starter_code": PLOT_STARTER,
        "test_code": block(
            """
            import unittest
            import matplotlib.pyplot as plt
            from solution import build_plot


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_axes(self):
                    fig, ax = build_plot([2, 5, 8, 6, 4])
                    self.assertEqual(len(ax.lines), 1)
                    self.assertEqual(ax.get_title(), "Температура")
                    self.assertEqual(ax.get_xlabel(), "Час")
                    self.assertEqual(ax.get_ylabel(), "Градусы")
                    self.assertEqual(ax.get_xlim(), (0.0, 5.0))
                    self.assertEqual(ax.get_ylim(), (-10.0, 30.0))
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Две линии и легенда",
        "description": block(
            """
            Уровень: средний. Библиотека: matplotlib.

            Напиши функцию build_plot(x, y1, y2), которая строит две линии:
            первую с подписью «A», вторую с подписью «B». Добавь легенду
            и заголовок «Сравнение». Верни кортеж (fig, ax).
            """
        ),
        "code_template": block(
            """
            import matplotlib.pyplot as plt

            def build_plot(x, y1, y2):
            {code}
            """
        ),
        "starter_code": PLOT_STARTER,
        "test_code": block(
            """
            import unittest
            import matplotlib.pyplot as plt
            from solution import build_plot


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_two_lines(self):
                    fig, ax = build_plot([1, 2, 3], [1, 4, 9], [2, 4, 6])
                    self.assertEqual(len(ax.lines), 2)
                    self.assertEqual([line.get_label() for line in ax.lines], ["A", "B"])
                    self.assertEqual(list(ax.lines[1].get_ydata()), [2, 4, 6])
                    self.assertIsNotNone(ax.get_legend())
                    self.assertEqual(ax.get_title(), "Сравнение")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Гистограмма",
        "description": block(
            """
            Уровень: средний. Библиотека: matplotlib.

            Напиши функцию build_plot(values), которая строит гистограмму
            с 5 столбцами. Добавь заголовок «Распределение», подпись оси X
            «Значение» и подпись оси Y «Частота». Верни кортеж (fig, ax).
            """
        ),
        "code_template": block(
            """
            import matplotlib.pyplot as plt

            def build_plot(values):
            {code}
            """
        ),
        "starter_code": PLOT_STARTER,
        "test_code": block(
            """
            import unittest
            import matplotlib.pyplot as plt
            from solution import build_plot


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_hist(self):
                    values = [1, 2, 2, 3, 3, 3, 4, 5]
                    fig, ax = build_plot(values)
                    self.assertEqual(len(ax.patches), 5)
                    self.assertEqual(
                        sum(p.get_height() for p in ax.patches), len(values)
                    )
                    self.assertEqual(ax.get_title(), "Распределение")
                    self.assertEqual(ax.get_xlabel(), "Значение")
                    self.assertEqual(ax.get_ylabel(), "Частота")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Точечная диаграмма",
        "description": block(
            """
            Уровень: средний. Библиотека: matplotlib.

            Напиши функцию build_plot(x, y), которая строит точечную диаграмму
            по точкам (x, y). Добавь заголовок «Зависимость», подписи осей «X» и «Y».
            Верни кортеж (fig, ax).
            """
        ),
        "code_template": block(
            """
            import matplotlib.pyplot as plt

            def build_plot(x, y):
            {code}
            """
        ),
        "starter_code": PLOT_STARTER,
        "test_code": block(
            """
            import unittest
            import matplotlib.pyplot as plt
            from solution import build_plot


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_scatter(self):
                    fig, ax = build_plot([1, 2, 3, 4], [2, 4, 3, 5])
                    self.assertEqual(len(ax.collections), 1)
                    offsets = ax.collections[0].get_offsets()
                    self.assertEqual(len(offsets), 4)
                    self.assertEqual([float(v) for v in offsets[:, 0]], [1, 2, 3, 4])
                    self.assertEqual([float(v) for v in offsets[:, 1]], [2, 4, 3, 5])
                    self.assertEqual(ax.get_title(), "Зависимость")
                    self.assertEqual(ax.get_xlabel(), "X")
                    self.assertEqual(ax.get_ylabel(), "Y")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Два подграфика",
        "description": block(
            """
            Уровень: сложный. Библиотека: matplotlib.

            Напиши функцию build_plot(values), которая создаёт фигуру с двумя
            подграфиками в один ряд. Слева — линейный график с заголовком «Линия»,
            справа — столбчатая диаграмма с заголовком «Столбцы».
            Верни кортеж (fig, axes).
            """
        ),
        "code_template": block(
            """
            import matplotlib.pyplot as plt

            def build_plot(values):
            {code}
            """
        ),
        "starter_code": SUBPLOTS_STARTER,
        "test_code": block(
            """
            import unittest
            import matplotlib.pyplot as plt
            from solution import build_plot


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_subplots(self):
                    fig, axes = build_plot([3, 1, 4, 2])
                    self.assertEqual(len(axes), 2)
                    self.assertEqual(axes[0].get_title(), "Линия")
                    self.assertEqual(len(axes[0].lines), 1)
                    self.assertEqual(
                        list(axes[0].lines[0].get_ydata()), [3, 1, 4, 2]
                    )
                    self.assertEqual(axes[1].get_title(), "Столбцы")
                    self.assertEqual(
                        [p.get_height() for p in axes[1].patches], [3, 1, 4, 2]
                    )
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Горизонтальная диаграмма с подписями",
        "description": block(
            """
            Уровень: сложный. Библиотека: matplotlib.

            Напиши функцию build_plot(categories, values), которая строит
            горизонтальную столбчатую диаграмму. Добавь заголовок «Рейтинг»,
            подпись оси X «Баллы» и подписи значений на столбцах с помощью ax.bar_label.
            Верни кортеж (fig, ax).
            """
        ),
        "code_template": block(
            """
            import matplotlib.pyplot as plt

            def build_plot(categories, values):
            {code}
            """
        ),
        "starter_code": PLOT_STARTER,
        "test_code": block(
            """
            import unittest
            import matplotlib.pyplot as plt
            from solution import build_plot


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_barh(self):
                    fig, ax = build_plot(["A", "B", "C"], [10, 20, 15])
                    self.assertEqual([p.get_width() for p in ax.patches], [10, 20, 15])
                    self.assertEqual(
                        [t.get_text() for t in ax.get_yticklabels()], ["A", "B", "C"]
                    )
                    texts = [text.get_text() for text in ax.texts]
                    for value in ["10", "20", "15"]:
                        self.assertIn(value, texts)
                    self.assertEqual(ax.get_title(), "Рейтинг")
                    self.assertEqual(ax.get_xlabel(), "Баллы")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Столбцы и линия тренда",
        "description": block(
            """
            Уровень: сложный. Библиотека: matplotlib.

            Напиши функцию build_plot(months, sales), которая строит столбчатую
            диаграмму продаж с подписью «Продажи», а поверх — горизонтальную линию
            на уровне среднего значения продаж. Линия оранжевая, пунктирная,
            с подписью «Тренд». Добавь легенду, заголовок «Продажи и тренд»
            и подпись оси Y «Количество». Верни кортеж (fig, ax).
            """
        ),
        "code_template": block(
            """
            import matplotlib.pyplot as plt

            def build_plot(months, sales):
            {code}
            """
        ),
        "starter_code": PLOT_STARTER,
        "test_code": block(
            """
            import unittest
            import matplotlib.pyplot as plt
            from solution import build_plot


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_bars_and_trend(self):
                    fig, ax = build_plot(["Янв", "Фев", "Мар"], [10, 20, 30])
                    self.assertEqual([p.get_height() for p in ax.patches], [10, 20, 30])
                    self.assertEqual(len(ax.lines), 1)
                    self.assertEqual(ax.lines[0].get_ydata()[0], 20)
                    self.assertIsNotNone(ax.get_legend())
                    labels = [t.get_text() for t in ax.get_legend().get_texts()]
                    self.assertIn("Продажи", labels)
                    self.assertIn("Тренд", labels)
                    self.assertEqual(ax.get_title(), "Продажи и тренд")
                    self.assertEqual(ax.get_ylabel(), "Количество")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
]


SEABORN_IMPORTS = (
    "import pandas as pd\n"
    "import seaborn as sns\n"
    "import matplotlib.pyplot as plt\n\n"
)


def seaborn_template(function_line):
    return SEABORN_IMPORTS + function_line + "\n{code}"


SEABORN_TESTS_HEADER = (
    block(
        """
        import unittest
        import pandas as pd
        import matplotlib.pyplot as plt
        from solution import build_plot
        """
    )
    + "\n\n\n"
)


SEABORN_TASKS = [
    {
        "title": "Линейный график seaborn",
        "description": block(
            """
            Уровень: простой. Библиотека: seaborn.

            В функцию build_plot(data) передаётся DataFrame с колонками day и value.
            Построй линейный график через sns.lineplot. Добавь заголовок «Продажи»,
            подпись оси X «День» и подпись оси Y «Сумма». Верни кортеж (fig, ax).
            """
        ),
        "code_template": seaborn_template("def build_plot(data):"),
        "starter_code": PLOT_STARTER,
        "test_code": SEABORN_TESTS_HEADER
        + block(
            """


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_lineplot(self):
                    df = pd.DataFrame({"day": [1, 2, 3, 4], "value": [10, 15, 12, 20]})
                    fig, ax = build_plot(df)
                    self.assertEqual(len(ax.lines), 1)
                    self.assertEqual(list(ax.lines[0].get_ydata()), [10, 15, 12, 20])
                    self.assertEqual(ax.get_title(), "Продажи")
                    self.assertEqual(ax.get_xlabel(), "День")
                    self.assertEqual(ax.get_ylabel(), "Сумма")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Столбчатая диаграмма seaborn",
        "description": block(
            """
            Уровень: простой. Библиотека: seaborn.

            В функцию build_plot(data) передаётся DataFrame с колонками category и amount.
            Построй столбчатую диаграмму через sns.barplot. Добавь заголовок
            «Продажи по категориям» и подпись оси Y «Сумма». Верни кортеж (fig, ax).
            """
        ),
        "code_template": seaborn_template("def build_plot(data):"),
        "starter_code": PLOT_STARTER,
        "test_code": SEABORN_TESTS_HEADER
        + block(
            """


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_barplot(self):
                    df = pd.DataFrame(
                        {"category": ["A", "B", "C"], "amount": [10, 20, 15]}
                    )
                    fig, ax = build_plot(df)
                    self.assertEqual([p.get_height() for p in ax.patches], [10, 20, 15])
                    self.assertEqual(
                        [t.get_text() for t in ax.get_xticklabels()], ["A", "B", "C"]
                    )
                    self.assertEqual(ax.get_title(), "Продажи по категориям")
                    self.assertEqual(ax.get_ylabel(), "Сумма")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Гистограмма seaborn",
        "description": block(
            """
            Уровень: простой. Библиотека: seaborn.

            В функцию build_plot(data) передаётся DataFrame с колонкой score.
            Построй гистограмму через sns.histplot с 5 столбцами и заголовком
            «Распределение оценок». Верни кортеж (fig, ax).
            """
        ),
        "code_template": seaborn_template("def build_plot(data):"),
        "starter_code": PLOT_STARTER,
        "test_code": SEABORN_TESTS_HEADER
        + block(
            """


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_histplot(self):
                    df = pd.DataFrame({"score": [1, 2, 2, 3, 3, 3, 4, 5]})
                    fig, ax = build_plot(df)
                    self.assertEqual(len(ax.patches), 5)
                    self.assertEqual(
                        sum(p.get_height() for p in ax.patches), len(df)
                    )
                    self.assertEqual(ax.get_title(), "Распределение оценок")
                    self.assertEqual(ax.get_xlabel(), "score")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Точечная диаграмма с группами",
        "description": block(
            """
            Уровень: средний. Библиотека: seaborn.

            В функцию build_plot(data) передаётся DataFrame с колонками x, y и group.
            Построй точечную диаграмму через sns.scatterplot с раскраской по group
            и заголовком «Группы». Верни кортеж (fig, ax).
            """
        ),
        "code_template": seaborn_template("def build_plot(data):"),
        "starter_code": PLOT_STARTER,
        "test_code": SEABORN_TESTS_HEADER
        + block(
            """


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_scatterplot(self):
                    df = pd.DataFrame(
                        {
                            "x": [1, 2, 3, 4],
                            "y": [2, 4, 3, 5],
                            "group": ["A", "A", "B", "B"],
                        }
                    )
                    fig, ax = build_plot(df)
                    self.assertGreaterEqual(len(ax.collections), 1)
                    self.assertEqual(
                        sum(len(c.get_offsets()) for c in ax.collections), 4
                    )
                    self.assertIsNotNone(ax.get_legend())
                    legend_labels = [
                        t.get_text() for t in ax.get_legend().get_texts()
                    ]
                    self.assertIn("A", legend_labels)
                    self.assertIn("B", legend_labels)
                    self.assertEqual(ax.get_title(), "Группы")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Диаграмма размаха (boxplot)",
        "description": block(
            """
            Уровень: средний. Библиотека: seaborn.

            В функцию build_plot(data) передаётся DataFrame с колонками group и value.
            Построй диаграмму размаха через sns.boxplot и добавь заголовок
            «Распределение по группам». Верни кортеж (fig, ax).
            """
        ),
        "code_template": seaborn_template("def build_plot(data):"),
        "starter_code": PLOT_STARTER,
        "test_code": SEABORN_TESTS_HEADER
        + block(
            """


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_boxplot(self):
                    df = pd.DataFrame(
                        {
                            "group": ["A", "A", "A", "B", "B", "B"],
                            "value": [1, 2, 3, 4, 5, 6],
                        }
                    )
                    fig, ax = build_plot(df)
                    self.assertEqual(len(ax.patches), 2)
                    self.assertEqual(
                        [t.get_text() for t in ax.get_xticklabels()], ["A", "B"]
                    )
                    self.assertEqual(ax.get_title(), "Распределение по группам")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Тепловая карта",
        "description": block(
            """
            Уровень: средний. Библиотека: seaborn.

            В функцию build_plot(data) передаётся DataFrame с числами.
            Построй тепловую карту через sns.heatmap: включи подписи значений
            (annot=True), используй палитру Blues и заголовок «Матрица».
            Верни кортеж (fig, ax).
            """
        ),
        "code_template": seaborn_template("def build_plot(data):"),
        "starter_code": PLOT_STARTER,
        "test_code": SEABORN_TESTS_HEADER
        + block(
            """


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_heatmap(self):
                    df = pd.DataFrame(
                        [[1, 2, 3], [4, 5, 6]],
                        index=["r1", "r2"],
                        columns=["c1", "c2", "c3"],
                    )
                    fig, ax = build_plot(df)
                    self.assertEqual(len(ax.collections), 1)
                    self.assertEqual(len(ax.texts), 6)
                    self.assertEqual(
                        sorted(text.get_text() for text in ax.texts),
                        sorted(["1", "2", "3", "4", "5", "6"]),
                    )
                    self.assertEqual(
                        [t.get_text() for t in ax.get_xticklabels()],
                        ["c1", "c2", "c3"],
                    )
                    self.assertEqual(ax.get_title(), "Матрица")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Группированная столбчатая диаграмма",
        "description": block(
            """
            Уровень: сложный. Библиотека: seaborn.

            В функцию build_plot(data) передаётся DataFrame с колонками month,
            product и sales. Построй столбчатую диаграмму через sns.barplot
            с группировкой по product и заголовком «Продажи по товарам».
            Верни кортеж (fig, ax).
            """
        ),
        "code_template": seaborn_template("def build_plot(data):"),
        "starter_code": PLOT_STARTER,
        "test_code": SEABORN_TESTS_HEADER
        + block(
            """


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_grouped_barplot(self):
                    df = pd.DataFrame(
                        {
                            "month": ["Янв", "Янв", "Фев", "Фев"],
                            "product": ["A", "B", "A", "B"],
                            "sales": [10, 15, 20, 25],
                        }
                    )
                    fig, ax = build_plot(df)
                    heights = [
                        round(p.get_height())
                        for p in ax.patches
                        if p.get_height() > 0
                    ]
                    self.assertEqual(sorted(heights), [10, 15, 20, 25])
                    self.assertEqual(
                        [t.get_text() for t in ax.get_xticklabels()], ["Янв", "Фев"]
                    )
                    self.assertIsNotNone(ax.get_legend())
                    legend_labels = [
                        t.get_text() for t in ax.get_legend().get_texts()
                    ]
                    self.assertIn("A", legend_labels)
                    self.assertIn("B", legend_labels)
                    self.assertEqual(ax.get_title(), "Продажи по товарам")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Точечная диаграмма с линией регрессии",
        "description": block(
            """
            Уровень: сложный. Библиотека: seaborn.

            В функцию build_plot(data) передаётся DataFrame с колонками x и y.
            Построй точечную диаграмму с линией регрессии через sns.regplot
            и добавь заголовок «Зависимость». Верни кортеж (fig, ax).
            """
        ),
        "code_template": seaborn_template("def build_plot(data):"),
        "starter_code": PLOT_STARTER,
        "test_code": SEABORN_TESTS_HEADER
        + block(
            """


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_regplot(self):
                    df = pd.DataFrame(
                        {"x": [1, 2, 3, 4, 5], "y": [2, 4, 5, 8, 9]}
                    )
                    fig, ax = build_plot(df)
                    scatter = [
                        c
                        for c in ax.collections
                        if hasattr(c, "get_offsets") and len(c.get_offsets()) == len(df)
                    ]
                    self.assertEqual(len(scatter), 1)
                    self.assertEqual(len(ax.lines), 1)
                    self.assertEqual(ax.get_title(), "Зависимость")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Скрипичная диаграмма (violinplot)",
        "description": block(
            """
            Уровень: сложный. Библиотека: seaborn.

            В функцию build_plot(data) передаётся DataFrame с колонками group и value.
            Построй скрипичную диаграмму через sns.violinplot и добавь заголовок
            «Скрипичная диаграмма». Верни кортеж (fig, ax).
            """
        ),
        "code_template": seaborn_template("def build_plot(data):"),
        "starter_code": PLOT_STARTER,
        "test_code": SEABORN_TESTS_HEADER
        + block(
            """


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_violinplot(self):
                    df = pd.DataFrame(
                        {
                            "group": ["A", "A", "A", "A", "B", "B", "B", "B"],
                            "value": [1, 2, 3, 4, 2, 3, 4, 5],
                        }
                    )
                    fig, ax = build_plot(df)
                    self.assertGreaterEqual(len(ax.collections), 2)
                    self.assertEqual(
                        [t.get_text() for t in ax.get_xticklabels()], ["A", "B"]
                    )
                    self.assertEqual(ax.get_title(), "Скрипичная диаграмма")
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
    {
        "title": "Панель из двух графиков seaborn",
        "description": block(
            """
            Уровень: сложный. Библиотека: seaborn.

            В функцию build_plot(data) передаётся DataFrame с колонками category
            и sales. Создай фигуру с двумя подграфиками в один ряд. Слева построй
            sns.barplot с заголовком «Средние продажи», справа — sns.boxplot
            с заголовком «Разброс». Верни кортеж (fig, axes).
            """
        ),
        "code_template": seaborn_template("def build_plot(data):"),
        "starter_code": SUBPLOTS_STARTER,
        "test_code": SEABORN_TESTS_HEADER
        + block(
            """


            class TestPlot(unittest.TestCase):
                def tearDown(self):
                    plt.close("all")

                def test_dashboard(self):
                    df = pd.DataFrame(
                        {
                            "category": ["A", "A", "B", "B", "B"],
                            "sales": [10, 20, 30, 40, 50],
                        }
                    )
                    fig, axes = build_plot(df)
                    self.assertEqual(len(axes), 2)
                    self.assertEqual(axes[0].get_title(), "Средние продажи")
                    self.assertEqual(
                        [p.get_height() for p in axes[0].patches], [15, 40]
                    )
                    self.assertEqual(axes[1].get_title(), "Разброс")
                    self.assertEqual(
                        [t.get_text() for t in axes[1].get_xticklabels()],
                        ["A", "B"],
                    )
            """
        ),
        "memory_limit": 512,
        "time_limit": 12,
    },
]


def seed_tasks(apps, schema_editor):
    Section = apps.get_model("tasks", "Section")
    Task = apps.get_model("tasks", "Task")
    TaskCase = apps.get_model("tasks", "TaskCase")

    groups = [
        ("python", "Базовый Python", 1, PYTHON_TASKS),
        ("pandas", "Pandas", 2, PANDAS_TASKS),
        ("matplotlib", "Matplotlib", 3, MATPLOTLIB_TASKS),
        ("seaborn", "Seaborn", 4, SEABORN_TASKS),
    ]

    for slug, name, order, tasks in groups:
        section, _ = Section.objects.update_or_create(
            slug=slug,
            defaults={"name": name, "order": order},
        )
        for data in tasks:
            case_pairs = data.get("cases", [])
            task, created = Task.objects.get_or_create(
                section=section,
                title=data["title"],
                defaults={
                    "description": data["description"],
                    "code_template": data["code_template"],
                    "starter_code": data["starter_code"],
                    "test_mode": "unittest" if data.get("test_code") else "cases",
                    "function_name": data.get("function_name", "solve"),
                    "test_code": data.get("test_code", ""),
                    "memory_limit": data["memory_limit"],
                    "time_limit": data["time_limit"],
                },
            )
            if created:
                for input_data, expected_output in case_pairs:
                    TaskCase.objects.create(
                        task=task,
                        input_data=input_data,
                        expected_output=expected_output,
                    )


def remove_seed_tasks(apps, schema_editor):
    Section = apps.get_model("tasks", "Section")
    Task = apps.get_model("tasks", "Task")

    seeded_titles = [
        data["title"]
        for tasks in (PYTHON_TASKS, PANDAS_TASKS, MATPLOTLIB_TASKS, SEABORN_TASKS)
        for data in tasks
    ]
    Task.objects.filter(title__in=seeded_titles).delete()
    Section.objects.filter(slug__in=["pandas", "matplotlib", "seaborn"]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("tasks", "0009_task_memory_limit_task_time_limit"),
    ]

    operations = [
        migrations.RunPython(seed_tasks, remove_seed_tasks),
    ]
