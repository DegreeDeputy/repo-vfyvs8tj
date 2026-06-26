"""Tests for the UserService."""

import pytest

from src.services.user_service import UserService


@pytest.fixture
def service():
    """Create a fresh UserService for each test."""
    return UserService()


@pytest.fixture
def populated_service():
    """Create a UserService with some users."""
    svc = UserService()
    svc.create_user("alice", "alice@example.com", first_name="Alice", last_name="Smith")
    svc.create_user("bob", "bob@example.com", first_name="Bob", last_name="Jones")
    svc.create_user("charlie", "charlie@example.com", first_name="Charlie")
    return svc


class TestCreateUser:
    def test_create_basic_user(self, service):
        user = service.create_user("john", "john@example.com")
        assert user.username == "john"
        assert user.email == "john@example.com"

    def test_create_user_with_kwargs(self, service):
        user = service.create_user(
            "jane", "jane@example.com", first_name="Jane", last_name="Doe"
        )
        assert user.first_name == "Jane"
        assert user.last_name == "Doe"

    def test_create_duplicate_raises(self, service):
        service.create_user("john", "john@example.com")
        with pytest.raises(ValueError, match="already exists"):
            service.create_user("john", "other@example.com")

    def test_create_empty_username_raises(self, service):
        with pytest.raises(ValueError, match="Username cannot be empty"):
            service.create_user("", "test@example.com")

    def test_create_empty_email_raises(self, service):
        with pytest.raises(ValueError, match="Email cannot be empty"):
            service.create_user("test", "")

    def test_count_increments(self, service):
        assert service.count == 0
        service.create_user("user1", "u1@e.com")
        assert service.count == 1
        service.create_user("user2", "u2@e.com")
        assert service.count == 2


class TestGetUser:
    def test_get_existing_user(self, populated_service):
        user = populated_service.get_user("alice")
        assert user is not None
        assert user.username == "alice"

    def test_get_nonexistent_user(self, populated_service):
        assert populated_service.get_user("nonexistent") is None

    def test_get_all_users(self, populated_service):
        users = populated_service.get_all_users()
        assert len(users) == 3
        usernames = [u.username for u in users]
        assert "alice" in usernames
        assert "bob" in usernames


class TestUpdateUser:
    def test_update_existing_user(self, populated_service):
        user = populated_service.update_user("alice", first_name="Alicia")
        assert user is not None
        assert user.first_name == "Alicia"

    def test_update_nonexistent_user(self, populated_service):
        result = populated_service.update_user("nobody", first_name="Test")
        assert result is None

    def test_update_multiple_fields(self, populated_service):
        user = populated_service.update_user(
            "bob", first_name="Robert", last_name="Johnson"
        )
        assert user.first_name == "Robert"
        assert user.last_name == "Johnson"


class TestDeleteUser:
    def test_delete_existing_user(self, populated_service):
        assert populated_service.delete_user("alice") is True
        assert populated_service.get_user("alice") is None
        assert populated_service.count == 2

    def test_delete_nonexistent_user(self, populated_service):
        assert populated_service.delete_user("nobody") is False
        assert populated_service.count == 3


class TestSearchUsers:
    def test_search_by_username(self, populated_service):
        results = populated_service.search_users("ali")
        assert len(results) == 1
        assert results[0].username == "alice"

    def test_search_by_email(self, populated_service):
        results = populated_service.search_users("bob@")
        assert len(results) == 1
        assert results[0].username == "bob"

    def test_search_no_results(self, populated_service):
        results = populated_service.search_users("zzz")
        assert len(results) == 0

    def test_search_case_insensitive(self, populated_service):
        results = populated_service.search_users("ALICE")
        assert len(results) == 1


class TestUserActivation:
    def test_deactivate_user(self, populated_service):
        assert populated_service.deactivate_user("alice") is True
        user = populated_service.get_user("alice")
        assert user.is_active is False

    def test_deactivate_nonexistent(self, populated_service):
        assert populated_service.deactivate_user("nobody") is False

    def test_activate_user(self, populated_service):
        populated_service.deactivate_user("alice")
        assert populated_service.activate_user("alice") is True
        user = populated_service.get_user("alice")
        assert user.is_active is True

    def test_activate_nonexistent(self, populated_service):
        assert populated_service.activate_user("nobody") is False

    def test_get_active_users(self, populated_service):
        populated_service.deactivate_user("bob")
        active = populated_service.get_active_users()
        assert len(active) == 2
        usernames = [u.username for u in active]
        assert "bob" not in usernames


class TestUserRoles:
    def test_assign_role(self, populated_service):
        assert populated_service.assign_role("alice", "admin") is True
        user = populated_service.get_user("alice")
        assert user.has_role("admin") is True

    def test_assign_role_nonexistent_user(self, populated_service):
        assert populated_service.assign_role("nobody", "admin") is False

    def test_revoke_role(self, populated_service):
        populated_service.assign_role("alice", "admin")
        assert populated_service.revoke_role("alice", "admin") is True
        user = populated_service.get_user("alice")
        assert user.has_role("admin") is False

    def test_revoke_role_nonexistent_user(self, populated_service):
        assert populated_service.revoke_role("nobody", "admin") is False

    def test_get_users_by_role(self, populated_service):
        populated_service.assign_role("alice", "admin")
        populated_service.assign_role("bob", "admin")
        admins = populated_service.get_users_by_role("admin")
        assert len(admins) == 2
        usernames = [u.username for u in admins]
        assert "alice" in usernames
        assert "bob" in usernames
