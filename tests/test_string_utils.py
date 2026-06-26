"""Tests for string utility functions."""

import pytest

from src.utils.string_utils import StringUtils


class TestReverse:
    def test_reverse_basic(self):
        assert StringUtils.reverse("hello") == "olleh"

    def test_reverse_empty(self):
        assert StringUtils.reverse("") == ""

    def test_reverse_single_char(self):
        assert StringUtils.reverse("a") == "a"

    def test_reverse_type_error(self):
        with pytest.raises(TypeError):
            StringUtils.reverse(123)


class TestIsPalindrome:
    def test_palindrome_true(self):
        assert StringUtils.is_palindrome("racecar") is True

    def test_palindrome_false(self):
        assert StringUtils.is_palindrome("hello") is False

    def test_palindrome_with_spaces(self):
        assert StringUtils.is_palindrome("race car") is True

    def test_palindrome_case_insensitive(self):
        assert StringUtils.is_palindrome("RaceCar") is True

    def test_palindrome_type_error(self):
        with pytest.raises(TypeError):
            StringUtils.is_palindrome(123)


class TestTruncate:
    def test_truncate_short_string(self):
        assert StringUtils.truncate("hi", 10) == "hi"

    def test_truncate_long_string(self):
        assert StringUtils.truncate("hello world", 8) == "hello..."

    def test_truncate_custom_suffix(self):
        assert StringUtils.truncate("hello world", 8, "~") == "hello w~"

    def test_truncate_negative_length(self):
        with pytest.raises(ValueError):
            StringUtils.truncate("hello", -1)

    def test_truncate_type_error(self):
        with pytest.raises(TypeError):
            StringUtils.truncate(123, 5)

    def test_truncate_max_length_shorter_than_suffix(self):
        assert StringUtils.truncate("hello world", 2) == "he"


class TestCapitalizeWords:
    def test_basic(self):
        assert StringUtils.capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert StringUtils.capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert StringUtils.capitalize_words("hello") == "Hello"

    def test_empty_string(self):
        assert StringUtils.capitalize_words("") == ""

    def test_type_error(self):
        with pytest.raises(TypeError):
            StringUtils.capitalize_words(123)


class TestCountVowels:
    def test_basic(self):
        assert StringUtils.count_vowels("hello") == 2

    def test_no_vowels(self):
        assert StringUtils.count_vowels("xyz") == 0

    def test_all_vowels(self):
        assert StringUtils.count_vowels("aeiou") == 5

    def test_case_insensitive(self):
        assert StringUtils.count_vowels("AEIOU") == 5

    def test_empty(self):
        assert StringUtils.count_vowels("") == 0

    def test_type_error(self):
        with pytest.raises(TypeError):
            StringUtils.count_vowels(123)


class TestSnakeToCamel:
    def test_basic(self):
        assert StringUtils.snake_to_camel("hello_world") == "helloWorld"

    def test_multiple_words(self):
        assert StringUtils.snake_to_camel("one_two_three") == "oneTwoThree"

    def test_single_word(self):
        assert StringUtils.snake_to_camel("hello") == "hello"

    def test_empty_string(self):
        assert StringUtils.snake_to_camel("") == ""

    def test_type_error(self):
        with pytest.raises(TypeError):
            StringUtils.snake_to_camel(123)


class TestCamelToSnake:
    def test_basic(self):
        assert StringUtils.camel_to_snake("helloWorld") == "hello_world"

    def test_multiple_words(self):
        assert StringUtils.camel_to_snake("oneTwoThree") == "one_two_three"

    def test_single_word(self):
        assert StringUtils.camel_to_snake("hello") == "hello"

    def test_starts_with_upper(self):
        assert StringUtils.camel_to_snake("HelloWorld") == "hello_world"

    def test_type_error(self):
        with pytest.raises(TypeError):
            StringUtils.camel_to_snake(123)


class TestRemoveDuplicates:
    def test_basic(self):
        assert StringUtils.remove_duplicates("aabbcc") == "abc"

    def test_no_duplicates(self):
        assert StringUtils.remove_duplicates("abc") == "abc"

    def test_all_same(self):
        assert StringUtils.remove_duplicates("aaaa") == "a"

    def test_empty(self):
        assert StringUtils.remove_duplicates("") == ""

    def test_single_char(self):
        assert StringUtils.remove_duplicates("a") == "a"

    def test_type_error(self):
        with pytest.raises(TypeError):
            StringUtils.remove_duplicates(123)
