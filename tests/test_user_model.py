"""Tests for the User model."""

import pytest
from datetime import datetime

from src.models.user import User


class TestUserCreation:
    def test_create_basic_user(self):
        user = User(username="john", email="john@example.com")
        assert user.username == "john"
        assert user.email == "john@example.com"
        assert user.is_active is True
        assert user.roles == []

    def test_create_user_with_all_fields(self):
        user = User(
            username="jane",
            email="jane@example.com",
            first_name="Jane",
            last_name="Doe",
            is_active=False,
            roles=["admin"],
        )
        assert user.first_name == "Jane"
        assert user.last_name == "Doe"
        assert user.is_active is False
        assert user.roles == ["admin"]

    def test_created_at_default(self):
        user = User(username="test", email="test@test.com")
        assert isinstance(user.created_at, datetime)


class TestUserProperties:
    def test_full_name_both_parts(self):
        user = User(username="john", email="j@e.com", first_name="John", last_name="Doe")
        assert user.full_name == "John Doe"

    def test_full_name_first_only(self):
        user = User(username="john", email="j@e.com", first_name="John")
        assert user.full_name == "John"

    def test_full_name_last_only(self):
        user = User(username="john", email="j@e.com", last_name="Doe")
        assert user.full_name == "Doe"

    def test_full_name_empty(self):
        user = User(username="john", email="j@e.com")
        assert user.full_name == ""

    def test_display_name_with_full_name(self):
        user = User(username="john", email="j@e.com", first_name="John", last_name="Doe")
        assert user.display_name == "John Doe"

    def test_display_name_falls_back_to_username(self):
        user = User(username="john", email="j@e.com")
        assert user.display_name == "john"


class TestUserRoles:
    def test_has_role_true(self):
        user = User(username="admin", email="a@e.com", roles=["admin"])
        assert user.has_role("admin") is True

    def test_has_role_false(self):
        user = User(username="user", email="u@e.com")
        assert user.has_role("admin") is False

    def test_add_role(self):
        user = User(username="user", email="u@e.com")
        user.add_role("editor")
        assert "editor" in user.roles

    def test_add_role_no_duplicate(self):
        user = User(username="user", email="u@e.com", roles=["editor"])
        user.add_role("editor")
        assert user.roles.count("editor") == 1

    def test_add_empty_role_raises(self):
        user = User(username="user", email="u@e.com")
        with pytest.raises(ValueError, match="Cannot add an empty string"):
            user.add_role("")

    def test_remove_role(self):
        user = User(username="user", email="u@e.com", roles=["admin", "editor"])
        user.remove_role("admin")
        assert "admin" not in user.roles
        assert "editor" in user.roles

    def test_remove_nonexistent_role(self):
        user = User(username="user", email="u@e.com")
        user.remove_role("nonexistent")
        assert user.roles == []


class TestUserActivation:
    def test_deactivate(self):
        user = User(username="user", email="u@e.com")
        user.deactivate()
        assert user.is_active is False

    def test_activate(self):
        user = User(username="user", email="u@e.com", is_active=False)
        user.activate()
        assert user.is_active is True


class TestUserSerialization:
    def test_to_dict(self):
        user = User(
            username="john",
            email="john@example.com",
            first_name="John",
            last_name="Doe",
            roles=["admin"],
        )
        data = user.to_dict()
        assert data["username"] == "john"
        assert data["email"] == "john@example.com"
        assert data["first_name"] == "John"
        assert data["last_name"] == "Doe"
        assert data["roles"] == ["admin"]
        assert "created_at" in data

    def test_from_dict(self):
        data = {
            "username": "jane",
            "email": "jane@example.com",
            "first_name": "Jane",
            "last_name": "Smith",
            "is_active": True,
            "roles": ["user"],
            "created_at": "2024-01-01T12:00:00",
        }
        user = User.from_dict(data)
        assert user.username == "jane"
        assert user.email == "jane@example.com"
        assert user.first_name == "Jane"
        assert user.last_name == "Smith"
        assert user.roles == ["user"]

    def test_from_dict_minimal(self):
        data = {"username": "test", "email": "test@test.com"}
        user = User.from_dict(data)
        assert user.username == "test"
        assert user.is_active is True
        assert user.roles == []

    def test_from_dict_without_created_at(self):
        data = {"username": "test", "email": "test@test.com"}
        user = User.from_dict(data)
        assert isinstance(user.created_at, datetime)

    def test_roundtrip_serialization(self):
        original = User(
            username="roundtrip",
            email="rt@test.com",
            first_name="Round",
            last_name="Trip",
            roles=["admin", "editor"],
        )
        data = original.to_dict()
        restored = User.from_dict(data)
        assert restored.username == original.username
        assert restored.email == original.email
        assert restored.first_name == original.first_name
        assert restored.roles == original.roles
