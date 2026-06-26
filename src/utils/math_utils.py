"""Mathematical utility functions."""

from typing import List, Optional


class MathUtils:
    """Collection of mathematical utilities."""

    @staticmethod
    def factorial(n: int) -> int:
        """Calculate the factorial of a non-negative integer."""
        if not isinstance(n, int):
            raise TypeError("Input must be an integer")
        if n < 0:
            raise ValueError("Input must be non-negative")
        if n == 0:
            return 1
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result

    @staticmethod
    def fibonacci(n: int) -> List[int]:
        """Generate the first n Fibonacci numbers."""
        if not isinstance(n, int):
            raise TypeError("Input must be an integer")
        if n < 0:
            raise ValueError("Input must be non-negative")
        if n == 0:
            return []
        if n == 1:
            return [0]
        sequence = [0, 1]
        for _ in range(2, n):
            sequence.append(sequence[-1] + sequence[-2])
        return sequence

    @staticmethod
    def is_prime(n: int) -> bool:
        """Check if a number is prime."""
        if not isinstance(n, int):
            raise TypeError("Input must be an integer")
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        for i in range(3, int(n**0.5) + 1, 2):
            if n % i == 0:
                return False
        return True

    @staticmethod
    def gcd(a: int, b: int) -> int:
        """Calculate the greatest common divisor of two integers."""
        if not isinstance(a, int) or not isinstance(b, int):
            raise TypeError("Inputs must be integers")
        a, b = abs(a), abs(b)
        while b:
            a, b = b, a % b
        return a

    @staticmethod
    def lcm(a: int, b: int) -> int:
        """Calculate the least common multiple of two integers."""
        if not isinstance(a, int) or not isinstance(b, int):
            raise TypeError("Inputs must be integers")
        if a == 0 or b == 0:
            return 0
        return abs(a * b) // MathUtils.gcd(a, b)

    @staticmethod
    def mean(numbers: List[float]) -> Optional[float]:
        """Calculate the arithmetic mean of a list of numbers."""
        if not numbers:
            return None
        return sum(numbers) / len(numbers)

    @staticmethod
    def median(numbers: List[float]) -> Optional[float]:
        """Calculate the median of a list of numbers."""
        if not numbers:
            return None
        sorted_nums = sorted(numbers)
        n = len(sorted_nums)
        mid = n // 2
        if n % 2 == 0:
            return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
        return sorted_nums[mid]

    @staticmethod
    def standard_deviation(numbers: List[float]) -> Optional[float]:
        """Calculate the population standard deviation."""
        if not numbers or len(numbers) < 2:
            return None
        avg = MathUtils.mean(numbers)
        variance = sum((x - avg) ** 2 for x in numbers) / len(numbers)
        return variance**0.5

    @staticmethod
    def clamp(value: float, min_val: float, max_val: float) -> float:
        """Clamp a value between a minimum and maximum."""
        if min_val > max_val:
            raise ValueError("min_val must be less than or equal to max_val")
        return max(min_val, min(max_val, value))
