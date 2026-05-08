import pytest
from fibonacci import fibonacci, fibonacci_up_to


class TestFibonacciUpTo:
    def test_limit_zero(self):
        assert fibonacci_up_to(0) == [0]

    def test_limit_one(self):
        assert fibonacci_up_to(1) == [0, 1, 1]

    def test_limit_ten(self):
        assert fibonacci_up_to(10) == [0, 1, 1, 2, 3, 5, 8]

    def test_limit_hundred(self):
        result = fibonacci_up_to(100)
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
        assert result == expected

    def test_negative_limit(self):
        assert fibonacci_up_to(-5) == []


class TestFibonacci:
    def test_n_zero(self):
        assert fibonacci(0) == 0

    def test_n_one(self):
        assert fibonacci(1) == 1

    def test_n_two(self):
        assert fibonacci(2) == 1

    def test_n_ten(self):
        assert fibonacci(10) == 55

    def test_negative_n_raises_error(self):
        with pytest.raises(ValueError):
            fibonacci(-1)
