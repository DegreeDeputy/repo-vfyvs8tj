"""Tests for math utility functions."""

import pytest

from src.utils.math_utils import MathUtils


class TestFactorial:
    def test_factorial_zero(self):
        assert MathUtils.factorial(0) == 1

    def test_factorial_positive(self):
        assert MathUtils.factorial(5) == 120

    def test_factorial_one(self):
        assert MathUtils.factorial(1) == 1

    def test_factorial_negative(self):
        with pytest.raises(ValueError):
            MathUtils.factorial(-1)

    def test_factorial_type_error(self):
        with pytest.raises(TypeError):
            MathUtils.factorial(3.5)


class TestFibonacci:
    def test_fibonacci_zero(self):
        assert MathUtils.fibonacci(0) == []

    def test_fibonacci_one(self):
        assert MathUtils.fibonacci(1) == [0]

    def test_fibonacci_five(self):
        assert MathUtils.fibonacci(5) == [0, 1, 1, 2, 3]

    def test_fibonacci_negative(self):
        with pytest.raises(ValueError):
            MathUtils.fibonacci(-1)

    def test_fibonacci_type_error(self):
        with pytest.raises(TypeError):
            MathUtils.fibonacci(3.5)


class TestIsPrime:
    def test_prime_two(self):
        assert MathUtils.is_prime(2) is True

    def test_prime_large(self):
        assert MathUtils.is_prime(97) is True

    def test_not_prime(self):
        assert MathUtils.is_prime(4) is False

    def test_one_not_prime(self):
        assert MathUtils.is_prime(1) is False

    def test_zero_not_prime(self):
        assert MathUtils.is_prime(0) is False

    def test_negative_not_prime(self):
        assert MathUtils.is_prime(-5) is False

    def test_even_not_prime(self):
        assert MathUtils.is_prime(6) is False

    def test_odd_composite(self):
        assert MathUtils.is_prime(9) is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            MathUtils.is_prime(3.5)


class TestGcd:
    def test_basic(self):
        assert MathUtils.gcd(12, 8) == 4

    def test_coprime(self):
        assert MathUtils.gcd(7, 13) == 1

    def test_same_numbers(self):
        assert MathUtils.gcd(5, 5) == 5

    def test_one_zero(self):
        assert MathUtils.gcd(0, 5) == 5

    def test_negative_inputs(self):
        assert MathUtils.gcd(-12, 8) == 4

    def test_type_error(self):
        with pytest.raises(TypeError):
            MathUtils.gcd(1.5, 2)


class TestLcm:
    def test_basic(self):
        assert MathUtils.lcm(4, 6) == 12

    def test_coprime(self):
        assert MathUtils.lcm(3, 7) == 21

    def test_one_zero(self):
        assert MathUtils.lcm(0, 5) == 0

    def test_same_numbers(self):
        assert MathUtils.lcm(5, 5) == 5

    def test_type_error(self):
        with pytest.raises(TypeError):
            MathUtils.lcm(1.5, 2)


class TestMean:
    def test_basic(self):
        assert MathUtils.mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_element(self):
        assert MathUtils.mean([42]) == 42.0

    def test_empty_list(self):
        assert MathUtils.mean([]) is None

    def test_floats(self):
        assert MathUtils.mean([1.5, 2.5]) == 2.0


class TestMedian:
    def test_odd_count(self):
        assert MathUtils.median([1, 2, 3, 4, 5]) == 3

    def test_even_count(self):
        assert MathUtils.median([1, 2, 3, 4]) == 2.5

    def test_single_element(self):
        assert MathUtils.median([7]) == 7

    def test_empty_list(self):
        assert MathUtils.median([]) is None

    def test_unsorted_input(self):
        assert MathUtils.median([5, 1, 3]) == 3


class TestStandardDeviation:
    def test_basic(self):
        result = MathUtils.standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert result == pytest.approx(2.0, rel=1e-2)

    def test_uniform_values(self):
        assert MathUtils.standard_deviation([5, 5, 5, 5]) == 0.0

    def test_empty_list(self):
        assert MathUtils.standard_deviation([]) is None

    def test_single_element(self):
        assert MathUtils.standard_deviation([1]) is None


class TestClamp:
    def test_within_range(self):
        assert MathUtils.clamp(5, 1, 10) == 5

    def test_below_min(self):
        assert MathUtils.clamp(-5, 0, 10) == 0

    def test_above_max(self):
        assert MathUtils.clamp(15, 0, 10) == 10

    def test_at_min(self):
        assert MathUtils.clamp(0, 0, 10) == 0

    def test_at_max(self):
        assert MathUtils.clamp(10, 0, 10) == 10

    def test_invalid_range(self):
        with pytest.raises(ValueError):
            MathUtils.clamp(5, 10, 0)
