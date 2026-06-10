import pytest
from functions import divide, filter_positive

class TestDivide:

    # TC-B01: Базовое деление int на int
    def test_divide_b01(self):
        print("\nТест TC-B01")
        assert divide(10, 2) == 5.0

    # TC-B02: Деление с дробным результатом
    def test_divide_b02(self):
        print("\nТест TC-B02")
        assert divide(7, 2) == 3.5

    # TC-B03: Деление нуля
    def test_divide_b03(self):
        print("\nТест TC-B03")
        assert divide(0, 5) == 0.0

    # TC-B04: float / int
    def test_divide_b04(self):
        print("\nТест TC-B04")
        assert divide(5.5, 2) == 2.75

    # TC-B05: float / float
    def test_divide_b05(self):
        print("\nТест TC-B05")
        assert divide(1.5, 0.5) == 3.0

    # TC-B06: Деление на ноль (int)
    def test_divide_b06(self):
        print("\nТест TC-B06")
        with pytest.raises(ZeroDivisionError):
            divide(5, 0)

    # TC-B07: Деление float на ноль
    def test_divide_b07(self):
        print("\nТест TC-B07")
        with pytest.raises(ZeroDivisionError):
            divide(5.0, 0)

    # TC-B08: 0 / 0
    def test_divide_b08(self):
        print("\nТест TC-B08")
        with pytest.raises(ZeroDivisionError):
            divide(0, 0)

    # TC-B09: Отрицательный числитель
    def test_divide_b09(self):
        print("\nТест TC-B09")
        assert divide(-10, 2) == -5.0

    # TC-B10: Отрицательный знаменатель
    def test_divide_b10(self):
        print("\nТест TC-B10")
        assert divide(10, -2) == -5.0

    # TC-B11: Оба числа отрицательные
    def test_divide_b11(self):
        print("\nТест TC-B11")
        assert divide(-10, -2) == 5.0

    # TC-B12: Большие и малые числа
    def test_divide_b12(self):
        print("\nТест TC-B12")
        assert divide(1e10, 0.0001) == 1e14


class TestFilterPositive:

    # TC-C01: Все положительные
    def test_filter_c01(self):
        print("\nТест TC-C01")
        assert filter_positive([1, 2, 3]) == [1, 2, 3]

    # TC-C02: Нет положительных
    def test_filter_c02(self):
        print("\nТест TC-C02")
        assert filter_positive([-1, -2, 0]) == []

    # TC-C03: Смешанный список
    def test_filter_c03(self):
        print("\nТест TC-C03")
        assert filter_positive([1, -2, 3, -4]) == [1, 3]

    # TC-C04: Ноль исключен
    def test_filter_c04(self):
        print("\nТест TC-C04")
        assert filter_positive([0, 1, 2]) == [1, 2]

    # TC-C05: Пустой список
    def test_filter_c05(self):
        print("\nТест TC-C05")
        assert filter_positive([]) == []

    # TC-C06: Нечисловые значения (строки)
    def test_filter_c06(self):
        print("\nТест TC-C06")
        assert filter_positive(['a', 1, 2]) == [1, 2]

    # TC-C07: None в списке
    def test_filter_c07(self):
        print("\nТест TC-C07")
        assert filter_positive([None, 1, 2]) == [1, 2]

    # TC-C08: Нечисловое и отрицательное
    def test_filter_c08(self):
        print("\nТест TC-C08")
        assert filter_positive(['abc', -1]) == []

    # TC-C09: Положительные float
    def test_filter_c09(self):
        print("\nТест TC-C09")
        assert filter_positive([1.5, 2.7, -0.1]) == [1.5, 2.7]

    # TC-C10: Bool значения
    def test_filter_c10(self):
        print("\nТест TC-C10")
        assert filter_positive([True, 1, 2]) == [1, 2]

    # TC-C11: Большое положительное число
    def test_filter_c11(self):
        print("\nТест TC-C11")
        assert filter_positive([1000000]) == [1000000]

    # TC-C12: Очень маленькое положительное float
    def test_filter_c12(self):
        print("\nТест TC-C12")
        assert filter_positive([0.0001]) == [0.0001]