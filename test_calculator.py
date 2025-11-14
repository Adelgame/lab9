import pytest
from calculator import Calculator


class TestCalculator:
    @pytest.fixture
    def calc(self):
        """Фикстура для создания экземпляра калькулятора"""
        return Calculator()

    # Тесты для метода add
    @pytest.mark.parametrize("a, b, expected", [
        (2, 3, 5),           # положительные числа
        (-2, -3, -5),        # отрицательные числа
        (0, 5, 5),           # ноль + положительное
        (5, 0, 5),           # положительное + ноль
        (-5, 10, 5),         # отрицательное + положительное
        (2.5, 3.5, 6.0),     # дробные числа
        (-2.5, -1.5, -4.0),  # отрицательные дробные числа
    ])
    def test_add(self, calc, a, b, expected):
        """Тестирование метода сложения с различными наборами данных"""
        assert calc.add(a, b) == expected

    # Тесты для метода divide
    @pytest.mark.parametrize("a, b, expected", [
        (10, 2, 5),          # целочисленное деление
        (10, 4, 2.5),        # дробное деление
        (-10, 2, -5),        # отрицательное делимое
        (10, -2, -5),        # отрицательный делитель
        (0, 5, 0),           # ноль в делимом
        (7.5, 2.5, 3.0),     # дробные числа
    ])
    def test_divide_normal_cases(self, calc, a, b, expected):
        """Тестирование метода деления с корректными данными"""
        assert calc.divide(a, b) == expected

    def test_divide_by_zero(self, calc):
        """Тестирование возникновения исключения при делении на ноль"""
        with pytest.raises(ValueError) as exc_info:
            calc.divide(10, 0)
        
        assert str(exc_info.value) == "Деление на ноль невозможно"

    @pytest.mark.parametrize("a", [10, -5, 0, 7.5])
    def test_divide_by_zero_parametrized(self, calc, a):
        """Параметризованное тестирование деления на ноль"""
        with pytest.raises(ValueError) as exc_info:
            calc.divide(a, 0)
        
        assert str(exc_info.value) == "Деление на ноль невозможно"

    # Тесты для метода is_prime_number
    @pytest.mark.parametrize("n, expected", [
        (2, True),           # наименьшее простое число
        (3, True),           # простое число
        (17, True),          # простое число
        (29, True),          # простое число
        (4, False),          # составное число
        (9, False),          # составное число
        (15, False),         # составное число
        (1, False),          # граничный случай
        (0, False),          # граничный случай
        (-5, False),         # отрицательное число
        (2.5, False),        # дробное число
    ])
    def test_is_prime_number(self, calc, n, expected):
        """Тестирование проверки простых чисел"""
        assert calc.is_prime_number(n) == expected

    # Дополнительные тесты для граничных случаев простых чисел
    @pytest.mark.parametrize("prime", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])
    def test_is_prime_number_true_cases(self, calc, prime):
        """Тестирование известных простых чисел"""
        assert calc.is_prime_number(prime) == True

    @pytest.mark.parametrize("composite", [4, 6, 8, 9, 10, 12, 14, 15, 16, 18])
    def test_is_prime_number_false_cases(self, calc, composite):
        """Тестирование известных составных чисел"""
        assert calc.is_prime_number(composite) == False


# Дополнительные тесты для проверки типов данных
class TestCalculatorEdgeCases:
    @pytest.fixture
    def calc(self):
        return Calculator()

    def test_add_with_large_numbers(self, calc):
        """Тестирование сложения с большими числами"""
        assert calc.add(10**10, 10**10) == 2 * 10**10

    def test_divide_with_float_precision(self, calc):
        """Тестирование деления с проверкой точности дробных чисел"""
        result = calc.divide(1, 3)
        expected = 1/3
        assert abs(result - expected) < 1e-10