from textwrap import dedent

from django.db import migrations


def block(text):
    return dedent(text).strip("\n")


OOP_TASKS = [
    {
        "title": "Класс Point: точка на плоскости",
        "description": block(
            """
            Уровень: простой. Тема: классы.

            Дан класс Point с методами __init__ и move. Заполни два места для кода:
            в __init__ сохрани координаты в атрибутах self.x и self.y,
            а в move сдвинь точку на dx и dy.
            """
        ),
        "code_template": block(
            """
            class Point:
                def __init__(self, x, y):
            {code}

                def move(self, dx, dy):
            {code}

                def __str__(self):
                    return f"({self.x}, {self.y})"
            """
        ),
        "starter_code": block(
            """
                    self.x = x
                    self.y = y
            # ---
                    pass
            """
        ),
        "test_code": block(
            """
            import unittest
            from solution import Point


            class TestPoint(unittest.TestCase):
                def test_init_and_move(self):
                    point = Point(1, 2)
                    self.assertEqual(point.x, 1)
                    self.assertEqual(point.y, 2)
                    self.assertEqual(str(point), "(1, 2)")

                    point.move(3, -1)
                    self.assertEqual(point.x, 4)
                    self.assertEqual(point.y, 1)
                    self.assertEqual(str(point), "(4, 1)")
            """
        ),
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Класс Rectangle: площадь и периметр",
        "description": block(
            """
            Уровень: простой. Тема: классы.

            Дан класс Rectangle. Заполни три места для кода:
            __init__ сохраняет ширину и высоту в self.width и self.height,
            area возвращает площадь, perimeter — периметр.
            """
        ),
        "code_template": block(
            """
            class Rectangle:
                def __init__(self, width, height):
            {code}

                def area(self):
            {code}

                def perimeter(self):
            {code}
            """
        ),
        "starter_code": block(
            """
                    self.width = width
                    self.height = height
            # ---
                    return 0
            # ---
                    return 0
            """
        ),
        "test_code": block(
            """
            import unittest
            from solution import Rectangle


            class TestRectangle(unittest.TestCase):
                def test_area_and_perimeter(self):
                    rectangle = Rectangle(4, 3)
                    self.assertEqual(rectangle.width, 4)
                    self.assertEqual(rectangle.height, 3)
                    self.assertEqual(rectangle.area(), 12)
                    self.assertEqual(rectangle.perimeter(), 14)

                def test_square(self):
                    square = Rectangle(5, 5)
                    self.assertEqual(square.area(), 25)
                    self.assertEqual(square.perimeter(), 20)
            """
        ),
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Класс Counter: счётчик со сбросом",
        "description": block(
            """
            Уровень: простой. Тема: классы.

            Дан класс Counter. В __init__ сохрани стартовое значение в self.start
            и текущее значение в self.value. Метод increment увеличивает value на step,
            а reset возвращает value к стартовому значению.
            """
        ),
        "code_template": block(
            """
            class Counter:
                def __init__(self, start=0):
            {code}

                def increment(self, step=1):
            {code}

                def reset(self):
            {code}
            """
        ),
        "starter_code": block(
            """
                    self.start = start
                    self.value = start
            # ---
                    pass
            # ---
                    pass
            """
        ),
        "test_code": block(
            """
            import unittest
            from solution import Counter


            class TestCounter(unittest.TestCase):
                def test_counter(self):
                    counter = Counter()
                    self.assertEqual(counter.value, 0)

                    counter.increment()
                    counter.increment(4)
                    self.assertEqual(counter.value, 5)

                    counter.reset()
                    self.assertEqual(counter.value, 0)

                def test_custom_start(self):
                    counter = Counter(10)
                    counter.increment(5)
                    self.assertEqual(counter.value, 15)
                    counter.reset()
                    self.assertEqual(counter.value, 10)
            """
        ),
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Класс Student: оценки и средний балл",
        "description": block(
            """
            Уровень: средний. Тема: классы.

            Дан класс Student. В __init__ сохрани имя в self.name и создай пустой
            список оценок self.grades. Метод add_grade добавляет оценку в список,
            а average возвращает средний балл (0.0, если оценок ещё нет).
            """
        ),
        "code_template": block(
            """
            class Student:
                def __init__(self, name):
            {code}

                def add_grade(self, grade):
            {code}

                def average(self):
            {code}
            """
        ),
        "starter_code": block(
            """
                    self.name = name
                    self.grades = []
            # ---
                    pass
            # ---
                    return 0.0
            """
        ),
        "test_code": block(
            """
            import unittest
            from solution import Student


            class TestStudent(unittest.TestCase):
                def test_student(self):
                    student = Student("Анна")
                    self.assertEqual(student.name, "Анна")
                    self.assertEqual(student.grades, [])
                    self.assertEqual(student.average(), 0.0)

                    student.add_grade(5)
                    student.add_grade(4)
                    self.assertEqual(student.grades, [5, 4])
                    self.assertEqual(student.average(), 4.5)

                def test_only_one_grade(self):
                    student = Student("Борис")
                    student.add_grade(3)
                    self.assertEqual(student.average(), 3.0)
            """
        ),
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Класс BankAccount: счёт с проверками",
        "description": block(
            """
            Уровень: средний. Тема: классы.

            Дан класс BankAccount. В __init__ сохрани владельца в self.owner
            и баланс в self.balance. Метод deposit увеличивает баланс и выбрасывает
            ValueError, если сумма не положительная. Метод withdraw уменьшает баланс
            и выбрасывает ValueError, если сумма не положительная или больше баланса.
            """
        ),
        "code_template": block(
            """
            class BankAccount:
                def __init__(self, owner, balance=0):
            {code}

                def deposit(self, amount):
            {code}

                def withdraw(self, amount):
            {code}
            """
        ),
        "starter_code": block(
            """
                    self.owner = owner
                    self.balance = balance
            # ---
                    pass
            # ---
                    pass
            """
        ),
        "test_code": block(
            """
            import unittest
            from solution import BankAccount


            class TestBankAccount(unittest.TestCase):
                def test_account_operations(self):
                    account = BankAccount("Анна", 50)
                    self.assertEqual(account.owner, "Анна")
                    self.assertEqual(account.balance, 50)

                    account.deposit(100)
                    self.assertEqual(account.balance, 150)

                    account.withdraw(30)
                    self.assertEqual(account.balance, 120)

                def test_errors(self):
                    account = BankAccount("Борис")
                    with self.assertRaises(ValueError):
                        account.deposit(0)
                    with self.assertRaises(ValueError):
                        account.deposit(-10)
                    with self.assertRaises(ValueError):
                        account.withdraw(10)
                    with self.assertRaises(ValueError):
                        account.withdraw(-5)
                    self.assertEqual(account.balance, 0)
            """
        ),
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Класс Vector2D: сложение и сравнение",
        "description": block(
            """
            Уровень: средний. Тема: классы.

            Дан класс Vector2D. В __init__ сохрани координаты в self.x и self.y.
            Метод __add__ должен возвращать новый Vector2D — сумму векторов.
            Метод __eq__ сравнивает два вектора и возвращает False, если второй объект
            не является вектором.
            """
        ),
        "code_template": block(
            """
            class Vector2D:
                def __init__(self, x, y):
            {code}

                def __add__(self, other):
            {code}

                def __eq__(self, other):
            {code}

                def __str__(self):
                    return f"Vector2D({self.x}, {self.y})"
            """
        ),
        "starter_code": block(
            """
                    self.x = x
                    self.y = y
            # ---
                    pass
            # ---
                    pass
            """
        ),
        "test_code": block(
            """
            import unittest
            from solution import Vector2D


            class TestVector2D(unittest.TestCase):
                def test_init_and_str(self):
                    vector = Vector2D(1, 2)
                    self.assertEqual(vector.x, 1)
                    self.assertEqual(vector.y, 2)
                    self.assertEqual(str(vector), "Vector2D(1, 2)")

                def test_add(self):
                    result = Vector2D(1, 2) + Vector2D(3, 4)
                    self.assertIsInstance(result, Vector2D)
                    self.assertEqual(result.x, 4)
                    self.assertEqual(result.y, 6)

                def test_equality(self):
                    self.assertEqual(Vector2D(1, 2), Vector2D(1, 2))
                    self.assertNotEqual(Vector2D(1, 2), Vector2D(2, 1))
                    self.assertNotEqual(Vector2D(1, 2), "Vector2D(1, 2)")
            """
        ),
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Класс Stack: стек push и pop",
        "description": block(
            """
            Уровень: средний. Тема: классы.

            Дан класс Stack. В __init__ создай пустой список self.items.
            Метод push добавляет элемент в конец списка. Метод pop удаляет
            и возвращает последний элемент, а если стек пуст — выбрасывает IndexError.
            """
        ),
        "code_template": block(
            """
            class Stack:
                def __init__(self):
            {code}

                def push(self, item):
            {code}

                def pop(self):
            {code}

                def is_empty(self):
                    return len(self.items) == 0
            """
        ),
        "starter_code": block(
            """
                    self.items = []
            # ---
                    pass
            # ---
                    pass
            """
        ),
        "test_code": block(
            """
            import unittest
            from solution import Stack


            class TestStack(unittest.TestCase):
                def test_push_pop(self):
                    stack = Stack()
                    self.assertTrue(stack.is_empty())
                    stack.push(1)
                    stack.push(2)
                    stack.push(3)
                    self.assertFalse(stack.is_empty())
                    self.assertEqual(stack.pop(), 3)
                    self.assertEqual(stack.pop(), 2)
                    self.assertEqual(stack.pop(), 1)
                    self.assertTrue(stack.is_empty())

                def test_pop_empty(self):
                    stack = Stack()
                    with self.assertRaises(IndexError):
                        stack.pop()
            """
        ),
        "memory_limit": 128,
        "time_limit": 5,
    },
    {
        "title": "Классы Employee и Manager: наследование",
        "description": block(
            """
            Уровень: сложный. Тема: классы и наследование.

            Есть базовый класс Employee и наследник Manager. Заполни четыре места:
            Employee.__init__ сохраняет имя и оклад, Employee.yearly_salary возвращает
            оклад за 12 месяцев. Manager.__init__ вызывает конструктор родителя и
            сохраняет премию self.bonus, а Manager.yearly_salary возвращает годовой
            оклад плюс премию.
            """
        ),
        "code_template": block(
            """
            class Employee:
                def __init__(self, name, salary):
            {code}

                def yearly_salary(self):
            {code}


            class Manager(Employee):
                def __init__(self, name, salary, bonus):
            {code}

                def yearly_salary(self):
            {code}
            """
        ),
        "starter_code": block(
            """
                    self.name = name
                    self.salary = salary
            # ---
                    return 0
            # ---
                    pass
            # ---
                    return 0
            """
        ),
        "test_code": block(
            """
            import unittest
            from solution import Employee, Manager


            class TestEmployees(unittest.TestCase):
                def test_employee(self):
                    employee = Employee("Анна", 100)
                    self.assertEqual(employee.name, "Анна")
                    self.assertEqual(employee.yearly_salary(), 1200)

                def test_manager(self):
                    manager = Manager("Борис", 100, 500)
                    self.assertIsInstance(manager, Employee)
                    self.assertEqual(manager.name, "Борис")
                    self.assertEqual(manager.bonus, 500)
                    self.assertEqual(manager.yearly_salary(), 1700)
            """
        ),
        "memory_limit": 128,
        "time_limit": 8,
    },
    {
        "title": "Класс ShoppingCart: корзина покупок",
        "description": block(
            """
            Уровень: сложный. Тема: классы.

            Дан класс ShoppingCart. Реализуй четыре метода:
            __init__ создаёт пустую корзину;
            add(name, price, quantity=1) добавляет товар, а при повторном добавлении
            увеличивает его количество;
            remove(name) удаляет товар с указанным названием полностью
            (если товара нет — ничего не делает);
            total возвращает общую стоимость всех товаров.
            Внутреннее устройство корзины может быть любым.
            """
        ),
        "code_template": block(
            """
            class ShoppingCart:
                def __init__(self):
            {code}

                def add(self, name, price, quantity=1):
            {code}

                def remove(self, name):
            {code}

                def total(self):
            {code}
            """
        ),
        "starter_code": block(
            """
                    self.items = {}
            # ---
                    pass
            # ---
                    pass
            # ---
                    return 0
            """
        ),
        "test_code": block(
            """
            import unittest
            from solution import ShoppingCart


            class TestShoppingCart(unittest.TestCase):
                def test_add_and_total(self):
                    cart = ShoppingCart()
                    self.assertEqual(cart.total(), 0)
                    cart.add("Хлеб", 50, 2)
                    cart.add("Молоко", 80)
                    self.assertEqual(cart.total(), 180)
                    cart.add("Хлеб", 50, 1)
                    self.assertEqual(cart.total(), 230)

                def test_remove(self):
                    cart = ShoppingCart()
                    cart.add("Хлеб", 50, 2)
                    cart.add("Молоко", 80)
                    cart.remove("Хлеб")
                    self.assertEqual(cart.total(), 80)
                    cart.remove("Нет такого товара")
                    self.assertEqual(cart.total(), 80)
            """
        ),
        "memory_limit": 128,
        "time_limit": 8,
    },
    {
        "title": "Класс Fraction: арифметическая дробь",
        "description": block(
            """
            Уровень: сложный. Тема: классы.

            В шаблоне уже импортирована функция gcd из math. Реализуй класс Fraction:
            __init__ сохраняет числитель и знаменатель, сокращает дробь через gcd и
            выбрасывает ValueError при нулевом знаменателе; знаменатель всегда должен
            быть положительным. __add__ возвращает новую дробь — сумму.
            __str__ возвращает строку вида "числитель/знаменатель".
            """
        ),
        "code_template": block(
            """
            from math import gcd


            class Fraction:
                def __init__(self, numerator, denominator):
            {code}

                def __add__(self, other):
            {code}

                def __str__(self):
            {code}
            """
        ),
        "starter_code": block(
            """
                    self.numerator = numerator
                    self.denominator = denominator
            # ---
                    return self
            # ---
                    return ""
            """
        ),
        "test_code": block(
            """
            import unittest
            from solution import Fraction


            class TestFraction(unittest.TestCase):
                def test_reduction_and_str(self):
                    self.assertEqual(str(Fraction(1, 2)), "1/2")
                    self.assertEqual(str(Fraction(2, 4)), "1/2")
                    self.assertEqual(str(Fraction(-2, 4)), "-1/2")
                    self.assertEqual(str(Fraction(1, -2)), "-1/2")
                    self.assertEqual(str(Fraction(3, 1)), "3/1")

                def test_zero_denominator(self):
                    with self.assertRaises(ValueError):
                        Fraction(1, 0)

                def test_add(self):
                    result = Fraction(1, 2) + Fraction(1, 3)
                    self.assertIsInstance(result, Fraction)
                    self.assertEqual(str(result), "5/6")
                    self.assertEqual(str(Fraction(1, 2) + Fraction(1, 2)), "1/1")
            """
        ),
        "memory_limit": 128,
        "time_limit": 8,
    },
]


def seed_oop_tasks(apps, schema_editor):
    Section = apps.get_model("tasks", "Section")
    Task = apps.get_model("tasks", "Task")

    section, _ = Section.objects.update_or_create(
        slug="oop",
        defaults={"name": "Классы и ООП", "order": 5},
    )
    for data in OOP_TASKS:
        Task.objects.get_or_create(
            section=section,
            title=data["title"],
            defaults={
                "description": data["description"],
                "code_template": data["code_template"],
                "starter_code": data["starter_code"],
                "test_mode": "unittest",
                "function_name": "solve",
                "test_code": data["test_code"],
                "memory_limit": data["memory_limit"],
                "time_limit": data["time_limit"],
            },
        )


def remove_oop_tasks(apps, schema_editor):
    Section = apps.get_model("tasks", "Section")
    Task = apps.get_model("tasks", "Task")

    Task.objects.filter(title__in=[data["title"] for data in OOP_TASKS]).delete()
    Section.objects.filter(slug="oop").delete()


class Migration(migrations.Migration):

    dependencies = [
        ("tasks", "0010_seed_python_library_tasks"),
    ]

    operations = [
        migrations.RunPython(seed_oop_tasks, remove_oop_tasks),
    ]
