from django.db import migrations

SECTION = {'name': 'Численные вычисления Numpy/Scipy', 'slug': 'python_numpy_scipy', 'order': 0}

TASKS = [{'title': 'analyze — статистики массива',
  'description': 'Вам необходимо реализовать функцию analyze(arr), которая принимает список чисел '
                 'и возвращает словарь с ключами mean, median, std. Значения должны '
                 'соответствовать среднему арифметическому, медиане и стандартному отклонению по '
                 'генеральной совокупности. Для вычислений используйте библиотеку numpy. Входной '
                 'список всегда непустой.',
  'code_template': 'import numpy as np\r\ndef analyze(arr):\r\n{code}',
  'starter_code': '...',
  'test_mode': 'unittest',
  'function_name': 'solve',
  'test_code': 'import unittest\r\n'
               'import numpy as np\r\n'
               'from solution import analyze\r\n'
               '\r\n'
               'class TestAnalyze(unittest.TestCase):\r\n'
               '    def test_basic(self):\r\n'
               '        r = analyze([1, 2, 3, 4, 5])\r\n'
               "        self.assertAlmostEqual(r['mean'], 3.0)\r\n"
               "        self.assertAlmostEqual(r['median'], 3.0)\r\n"
               "        self.assertAlmostEqual(r['std'], float(np.std([1, 2, 3, 4, 5])))\r\n"
               '\r\n'
               '    def test_even(self):\r\n'
               '        r = analyze([1, 2, 3, 4])\r\n'
               "        self.assertAlmostEqual(r['mean'], 2.5)\r\n"
               "        self.assertAlmostEqual(r['median'], 2.5)\r\n"
               "        self.assertAlmostEqual(r['std'], float(np.std([1, 2, 3, 4])))\r\n"
               '\r\n'
               '    def test_single(self):\r\n'
               '        r = analyze([5.0])\r\n'
               "        self.assertAlmostEqual(r['mean'], 5.0)\r\n"
               "        self.assertAlmostEqual(r['median'], 5.0)\r\n"
               "        self.assertAlmostEqual(r['std'], 0.0)\r\n"
               '\r\n'
               '    def test_negative(self):\r\n'
               '        r = analyze([-3, -2, -1, 0, 1])\r\n'
               "        self.assertAlmostEqual(r['mean'], -1.0)\r\n"
               "        self.assertAlmostEqual(r['median'], -1.0)\r\n"
               "        self.assertAlmostEqual(r['std'], float(np.std([-3, -2, -1, 0, 1])))\r\n"
               '\r\n'
               '    def test_keys(self):\r\n'
               '        r = analyze([1, 2, 3])\r\n'
               "        self.assertEqual(set(r.keys()), {'mean', 'median', 'std'})\r\n"
               '\r\n'
               '\r\n'
               "if __name__ == '__main__':\r\n"
               '    unittest.main()',
  'memory_limit': 128,
  'time_limit': 5,
  'cases': []},
 {'title': 'normalize — z-нормализация массива',
  'description': 'Вам необходимо реализовать функцию normalize(arr), которая принимает список '
                 'чисел и возвращает список чисел, приведённых к нулевому среднему и единичному '
                 'стандартному отклонению по формуле (x - mean) / std. Для вычислений используйте '
                 'библиотеку numpy. Если стандартное отклонение равно нулю (все элементы '
                 'одинаковы), верните список из нулей той же длины. Входной список всегда '
                 'непустой.',
  'code_template': 'import numpy as np\r\n\r\n\r\ndef normalize(arr):\r\n{code}',
  'starter_code': '',
  'test_mode': 'unittest',
  'function_name': 'solve',
  'test_code': 'import unittest\r\n'
               'import numpy as np\r\n'
               'from solution import normalize\r\n'
               '\r\n'
               '\r\n'
               'class TestNormalize(unittest.TestCase):\r\n'
               '    def test_basic(self):\r\n'
               '        r = normalize([1, 2, 3, 4, 5])\r\n'
               '        expected = (np.array([1, 2, 3, 4, 5]) - 3.0) / np.std([1, 2, 3, 4, 5])\r\n'
               '        np.testing.assert_allclose(r, expected, atol=1e-9)\r\n'
               '\r\n'
               '    def test_mean_zero_std_one(self):\r\n'
               '        r = normalize([2, 4, 6, 8])\r\n'
               '        self.assertAlmostEqual(float(np.mean(r)), 0.0, places=9)\r\n'
               '        self.assertAlmostEqual(float(np.std(r)), 1.0, places=9)\r\n'
               '\r\n'
               '    def test_same_values(self):\r\n'
               '        r = normalize([5, 5, 5, 5])\r\n'
               '        self.assertEqual(list(r), [0.0, 0.0, 0.0, 0.0])\r\n'
               '\r\n'
               '    def test_single(self):\r\n'
               '        r = normalize([7.0])\r\n'
               '        self.assertEqual(list(r), [0.0])\r\n'
               '\r\n'
               '    def test_negative(self):\r\n'
               '        r = normalize([-2, 0, 2])\r\n'
               '        np.testing.assert_allclose(r, [-1.22474487, 0.0, 1.22474487], '
               'atol=1e-6)\r\n'
               '\r\n'
               '    def test_returns_list(self):\r\n'
               '        r = normalize([1, 2, 3])\r\n'
               '        self.assertIsInstance(r, list)\r\n'
               '\r\n'
               '\r\n'
               "if __name__ == '__main__':\r\n"
               '    unittest.main()',
  'memory_limit': 128,
  'time_limit': 5,
  'cases': []},
 {'title': 'dot_product — скалярное произведение векторов',
  'description': 'Вам необходимо реализовать функцию dot_product(a, b), которая принимает два '
                 'списка чисел одинаковой длины и возвращает их скалярное произведение как float. '
                 'Для вычислений используйте библиотеку numpy.',
  'code_template': 'import numpy as np\r\n\r\n\r\ndef dot_product(a, b):\r\n{code}',
  'starter_code': '',
  'test_mode': 'unittest',
  'function_name': 'solve',
  'test_code': 'import unittest\r\n'
               'from solution import dot_product\r\n'
               '\r\n'
               '\r\n'
               'class TestDotProduct(unittest.TestCase):\r\n'
               '    def test_basic(self):\r\n'
               '        self.assertAlmostEqual(dot_product([1, 2, 3], [4, 5, 6]), 32.0)\r\n'
               '\r\n'
               '    def test_orthogonal(self):\r\n'
               '        self.assertAlmostEqual(dot_product([1, 0], [0, 1]), 0.0)\r\n'
               '\r\n'
               '    def test_single(self):\r\n'
               '        self.assertAlmostEqual(dot_product([3.0], [4.0]), 12.0)\r\n'
               '\r\n'
               '    def test_negative(self):\r\n'
               '        self.assertAlmostEqual(dot_product([-1, 2, -3], [4, -5, 6]), -32.0)\r\n'
               '\r\n'
               '    def test_returns_float(self):\r\n'
               '        self.assertIsInstance(dot_product([1, 2], [3, 4]), float)\r\n'
               '\r\n'
               '\r\n'
               "if __name__ == '__main__':\r\n"
               '    unittest.main()',
  'memory_limit': 128,
  'time_limit': 5,
  'cases': []},
 {'title': 'count_above_mean — количество элементов выше среднего',
  'description': 'Вам необходимо реализовать функцию count_above_mean(arr), которая принимает '
                 'список чисел и возвращает целое число — количество элементов, строго больших '
                 'среднего арифметического. Для вычислений используйте библиотеку numpy. Входной '
                 'список всегда непустой.',
  'code_template': 'import numpy as np\r\n\r\n\r\ndef count_above_mean(arr):\r\n{code}',
  'starter_code': '',
  'test_mode': 'unittest',
  'function_name': 'solve',
  'test_code': 'import unittest\r\n'
               'from solution import count_above_mean\r\n'
               '\r\n'
               '\r\n'
               'class TestCountAboveMean(unittest.TestCase):\r\n'
               '    def test_basic(self):\r\n'
               '        self.assertEqual(count_above_mean([1, 2, 3, 4, 5]), 2)\r\n'
               '\r\n'
               '    def test_all_equal(self):\r\n'
               '        self.assertEqual(count_above_mean([5, 5, 5]), 0)\r\n'
               '\r\n'
               '    def test_single(self):\r\n'
               '        self.assertEqual(count_above_mean([10.0]), 0)\r\n'
               '\r\n'
               '    def test_negative(self):\r\n'
               '        self.assertEqual(count_above_mean([-1, 0, 1]), 1)\r\n'
               '\r\n'
               '    def test_returns_int(self):\r\n'
               '        self.assertIsInstance(count_above_mean([1, 2, 3]), int)\r\n'
               '\r\n'
               '\r\n'
               "if __name__ == '__main__':\r\n"
               '    unittest.main()',
  'memory_limit': 128,
  'time_limit': 5,
  'cases': []},
 {'title': 'moving_average — скользящее среднее',
  'description': 'Вам необходимо реализовать функцию moving_average(arr, window), которая '
                 'принимает список чисел и размер окна window, и возвращает список средних '
                 'значений по всем полным окнам (без дополнения краёв). Длина результата равна '
                 'len(arr) - window + 1. Для вычислений используйте библиотеку numpy. '
                 'Гарантируется, что 1 <= window <= len(arr).',
  'code_template': 'import numpy as np\r\n\r\n\r\ndef moving_average(arr, window):\r\n{code}',
  'starter_code': '',
  'test_mode': 'unittest',
  'function_name': 'solve',
  'test_code': 'import unittest\r\n'
               'import numpy as np\r\n'
               'from solution import moving_average\r\n'
               '\r\n'
               '\r\n'
               'class TestMovingAverage(unittest.TestCase):\r\n'
               '    def test_window_2(self):\r\n'
               '        r = moving_average([1, 2, 3, 4, 5], 2)\r\n'
               '        np.testing.assert_allclose(r, [1.5, 2.5, 3.5, 4.5], atol=1e-9)\r\n'
               '\r\n'
               '    def test_window_3(self):\r\n'
               '        r = moving_average([1, 2, 3, 4, 5], 3)\r\n'
               '        np.testing.assert_allclose(r, [2.0, 3.0, 4.0], atol=1e-9)\r\n'
               '\r\n'
               '    def test_window_1(self):\r\n'
               '        r = moving_average([1, 2, 3], 1)\r\n'
               '        np.testing.assert_allclose(r, [1.0, 2.0, 3.0], atol=1e-9)\r\n'
               '\r\n'
               '    def test_window_equals_len(self):\r\n'
               '        r = moving_average([1, 2, 3, 4], 4)\r\n'
               '        np.testing.assert_allclose(r, [2.5], atol=1e-9)\r\n'
               '\r\n'
               '    def test_returns_list(self):\r\n'
               '        self.assertIsInstance(moving_average([1, 2, 3], 2), list)\r\n'
               '\r\n'
               '\r\n'
               "if __name__ == '__main__':\r\n"
               '    unittest.main()',
  'memory_limit': 128,
  'time_limit': 5,
  'cases': []},
 {'title': 'integrate_poly — определённый интеграл',
  'description': 'Вам необходимо реализовать функцию integrate_poly(coeffs, a, b), которая '
                 'принимает коэффициенты многочлена (от старшей степени к младшей) и границы a, b, '
                 'и возвращает значение определённого интеграла на отрезке [a, b] как float. '
                 'Используйте scipy.integrate.quad и numpy.polyval.',
  'code_template': 'import numpy as np\r\n'
                   'from scipy.integrate import quad\r\n'
                   '\r\n'
                   '\r\n'
                   'def integrate_poly(coeffs, a, b):\r\n'
                   '{code}',
  'starter_code': '',
  'test_mode': 'cases',
  'function_name': 'solve',
  'test_code': '',
  'memory_limit': 128,
  'time_limit': 5,
  'cases': [{'function_name': 'integrate_poly',
             'input_data': '[1, 0, 0], 0, 1',
             'expected_output': '0.333333'},
            {'function_name': 'integrate_poly',
             'input_data': '[2, 1], 0, 2',
             'expected_output': '6.0'},
            {'function_name': 'integrate_poly',
             'input_data': '[5], 1, 3',
             'expected_output': '10.0'},
            {'function_name': 'integrate_poly',
             'input_data': '[3, 2, 1], 0, 1',
             'expected_output': '3.0'}]},
 {'title': 'find_root — корень уравнения',
  'description': 'Вам необходимо реализовать функцию find_root(coeffs, x0), которая находит корень '
                 'многочлена (коэффициенты от старшей степени к младшей) методом Ньютона, начиная '
                 'с начального приближения x0. Используйте scipy.optimize.newton.',
  'code_template': 'import numpy as np\r\n'
                   'from scipy.optimize import newton\r\n'
                   '\r\n'
                   '\r\n'
                   'def find_root(coeffs, x0):\r\n'
                   '{code}',
  'starter_code': '',
  'test_mode': 'unittest',
  'function_name': 'solve',
  'test_code': 'import unittest\r\n'
               'from solution import find_root\r\n'
               '\r\n'
               '\r\n'
               'class TestFindRoot(unittest.TestCase):\r\n'
               '    def test_sqrt2(self):\r\n'
               '        # x² - 2 = 0 → √2\r\n'
               '        self.assertAlmostEqual(find_root([1, 0, -2], 1.0), 2 ** 0.5, places=6)\r\n'
               '\r\n'
               '    def test_linear(self):\r\n'
               '        # 2x - 4 = 0 → x = 2\r\n'
               '        self.assertAlmostEqual(find_root([2, -4], 0.0), 2.0, places=6)\r\n'
               '\r\n'
               '    def test_cubic(self):\r\n'
               '        # x³ - x - 2 = 0, корень ≈ 1.52138\r\n'
               '        self.assertAlmostEqual(find_root([1, 0, -1, -2], 2.0), 1.5213797, '
               'places=5)\r\n'
               '\r\n'
               '    def test_returns_float(self):\r\n'
               '        self.assertIsInstance(find_root([1, -1], 0.0), float)\r\n'
               '\r\n'
               '\r\n'
               "if __name__ == '__main__':\r\n"
               '    unittest.main()',
  'memory_limit': 128,
  'time_limit': 5,
  'cases': []},
 {'title': 'norm_value — норма вектора',
  'description': 'Вам необходимо реализовать функцию norm_value(arr, p), которая принимает список '
                 'чисел и показатель p, и возвращает p-норму вектора как float. Используйте '
                 'scipy.linalg.norm.',
  'code_template': 'from scipy.linalg import norm\r\n\r\n\r\ndef norm_value(arr, p):\r\n{code}',
  'starter_code': '',
  'test_mode': 'unittest',
  'function_name': 'solve',
  'test_code': 'import unittest\r\n'
               'from solution import norm_value\r\n'
               '\r\n'
               '\r\n'
               'class TestNormValue(unittest.TestCase):\r\n'
               '    def test_l2(self):\r\n'
               '        self.assertAlmostEqual(norm_value([3, 4], 2), 5.0, places=6)\r\n'
               '\r\n'
               '    def test_l1(self):\r\n'
               '        self.assertAlmostEqual(norm_value([1, -2, 3], 1), 6.0, places=6)\r\n'
               '\r\n'
               '    def test_inf(self):\r\n'
               "        self.assertAlmostEqual(norm_value([1, -5, 3], float('inf')), 5.0, "
               'places=6)\r\n'
               '\r\n'
               '    def test_zero_vector(self):\r\n'
               '        self.assertAlmostEqual(norm_value([0, 0, 0], 2), 0.0, places=6)\r\n'
               '\r\n'
               '    def test_returns_float(self):\r\n'
               '        self.assertIsInstance(norm_value([1, 2], 2), float)\r\n'
               '\r\n'
               '\r\n'
               "if __name__ == '__main__':\r\n"
               '    unittest.main()',
  'memory_limit': 128,
  'time_limit': 5,
  'cases': []}]

def seed_numpy_scipy_tasks(apps, schema_editor):
    Section = apps.get_model("tasks", "Section")
    Task = apps.get_model("tasks", "Task")
    TaskCase = apps.get_model("tasks", "TaskCase")

    section, _ = Section.objects.update_or_create(
        slug=SECTION["slug"],
        defaults={"name": SECTION["name"], "order": SECTION["order"]},
    )
    for data in TASKS:
        task, created = Task.objects.get_or_create(
            section=section,
            title=data["title"],
            defaults={
                "description": data["description"],
                "code_template": data["code_template"],
                "starter_code": data["starter_code"],
                "test_mode": data["test_mode"],
                "function_name": data.get("function_name", "solve"),
                "test_code": data.get("test_code", ""),
                "memory_limit": data["memory_limit"],
                "time_limit": data["time_limit"],
            },
        )
        if created:
            for case in data.get("cases", []):
                TaskCase.objects.create(
                    task=task,
                    function_name=case.get("function_name", ""),
                    input_data=case.get("input_data", ""),
                    expected_output=case.get("expected_output", ""),
                )


def remove_numpy_scipy_tasks(apps, schema_editor):
    Section = apps.get_model("tasks", "Section")
    Task = apps.get_model("tasks", "Task")
    titles = [data["title"] for data in TASKS]
    Task.objects.filter(section__slug=SECTION["slug"], title__in=titles).delete()
    Section.objects.filter(slug=SECTION["slug"], tasks__isnull=True).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("tasks", "0012_submission"),
    ]

    operations = [
        migrations.RunPython(seed_numpy_scipy_tasks, remove_numpy_scipy_tasks),
    ]
