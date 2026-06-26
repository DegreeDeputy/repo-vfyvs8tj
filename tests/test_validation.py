"""Tests for the Validator utility."""

import pytest

from src.utils.validation import Validator


class TestEmailValidation:
    def test_valid_email(self):
        assert Validator.is_valid_email("user@example.com") is True

    def test_valid_email_with_subdomain(self):
        assert Validator.is_valid_email("user@mail.example.com") is True

    def test_valid_email_with_plus(self):
        assert Validator.is_valid_email("user+tag@example.com") is True

    def test_invalid_email_no_at(self):
        assert Validator.is_valid_email("userexample.com") is False

    def test_invalid_email_no_domain(self):
        assert Validator.is_valid_email("user@") is False

    def test_invalid_email_no_tld(self):
        assert Validator.is_valid_email("user@example") is False

    def test_invalid_email_non_string(self):
        assert Validator.is_valid_email(123) is False


class TestUrlValidation:
    def test_valid_http_url(self):
        assert Validator.is_valid_url("http://example.com") is True

    def test_valid_https_url(self):
        assert Validator.is_valid_url("https://example.com") is True

    def test_valid_url_with_path(self):
        assert Validator.is_valid_url("https://example.com/path/to/page") is True

    def test_invalid_url_no_scheme(self):
        assert Validator.is_valid_url("example.com") is False

    def test_invalid_url_ftp(self):
        assert Validator.is_valid_url("ftp://example.com") is False

    def test_invalid_url_non_string(self):
        assert Validator.is_valid_url(None) is False


class TestPhoneValidation:
    def test_valid_phone_simple(self):
        assert Validator.is_valid_phone("1234567890") is True

    def test_valid_phone_with_country_code(self):
        assert Validator.is_valid_phone("+11234567890") is True

    def test_valid_phone_with_dashes(self):
        assert Validator.is_valid_phone("123-456-7890") is True

    def test_valid_phone_with_spaces(self):
        assert Validator.is_valid_phone("123 456 7890") is True

    def test_invalid_phone_too_short(self):
        assert Validator.is_valid_phone("12345") is False

    def test_invalid_phone_non_string(self):
        assert Validator.is_valid_phone(1234567890) is False


class TestPasswordValidation:
    def test_strong_password(self):
        assert Validator.is_strong_password("Str0ng!Pass") is True

    def test_weak_no_uppercase(self):
        assert Validator.is_strong_password("str0ng!pass") is False

    def test_weak_no_lowercase(self):
        assert Validator.is_strong_password("STR0NG!PASS") is False

    def test_weak_no_digit(self):
        assert Validator.is_strong_password("Strong!Pass") is False

    def test_weak_no_special(self):
        assert Validator.is_strong_password("Str0ngPass") is False

    def test_weak_too_short(self):
        assert Validator.is_strong_password("S1!a") is False

    def test_custom_min_length(self):
        assert Validator.is_strong_password("S1!abcde", min_length=10) is False

    def test_non_string(self):
        assert Validator.is_strong_password(12345678) is False


class TestUsernameValidation:
    def test_valid_username(self):
        assert Validator.is_valid_username("john_doe") is True

    def test_valid_username_alphanumeric(self):
        assert Validator.is_valid_username("user123") is True

    def test_invalid_username_too_short(self):
        assert Validator.is_valid_username("ab") is False

    def test_invalid_username_too_long(self):
        assert Validator.is_valid_username("a" * 21) is False

    def test_invalid_username_special_chars(self):
        assert Validator.is_valid_username("user@name") is False

    def test_invalid_username_non_string(self):
        assert Validator.is_valid_username(123) is False

    def test_custom_length_limits(self):
        assert Validator.is_valid_username("ab", min_length=2, max_length=5) is True


class TestIPValidation:
    def test_valid_ip(self):
        assert Validator.is_valid_ip("192.168.1.1") is True

    def test_valid_ip_all_zeros(self):
        assert Validator.is_valid_ip("0.0.0.0") is True

    def test_valid_ip_max_values(self):
        assert Validator.is_valid_ip("255.255.255.255") is True

    def test_invalid_ip_too_few_octets(self):
        assert Validator.is_valid_ip("192.168.1") is False

    def test_invalid_ip_too_many_octets(self):
        assert Validator.is_valid_ip("192.168.1.1.1") is False

    def test_invalid_ip_value_over_255(self):
        assert Validator.is_valid_ip("256.1.1.1") is False

    def test_invalid_ip_negative(self):
        assert Validator.is_valid_ip("-1.0.0.0") is False

    def test_invalid_ip_leading_zeros(self):
        assert Validator.is_valid_ip("01.01.01.01") is False

    def test_invalid_ip_non_numeric(self):
        assert Validator.is_valid_ip("abc.def.ghi.jkl") is False

    def test_invalid_ip_non_string(self):
        assert Validator.is_valid_ip(192168) is False


class TestRangeCheck:
    def test_in_range(self):
        assert Validator.is_in_range(5, 1, 10) is True

    def test_at_min_boundary(self):
        assert Validator.is_in_range(1, 1, 10) is True

    def test_at_max_boundary(self):
        assert Validator.is_in_range(10, 1, 10) is True

    def test_below_range(self):
        assert Validator.is_in_range(0, 1, 10) is False

    def test_above_range(self):
        assert Validator.is_in_range(11, 1, 10) is False

    def test_incompatible_types(self):
        assert Validator.is_in_range("a", 1, 10) is False


class TestNonEmptyString:
    def test_non_empty(self):
        assert Validator.is_non_empty_string("hello") is True

    def test_empty_string(self):
        assert Validator.is_non_empty_string("") is False

    def test_whitespace_only(self):
        assert Validator.is_non_empty_string("   ") is False

    def test_non_string(self):
        assert Validator.is_non_empty_string(123) is False


class TestSanitizeInput:
    def test_strip_whitespace(self):
        assert Validator.sanitize_input("  hello  ") == "hello"

    def test_truncate_with_max_length(self):
        assert Validator.sanitize_input("hello world", max_length=5) == "hello"

    def test_no_truncation_when_short(self):
        assert Validator.sanitize_input("hi", max_length=10) == "hi"

    def test_no_max_length(self):
        long_text = "a" * 1000
        assert Validator.sanitize_input(long_text) == long_text

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            Validator.sanitize_input(123)
