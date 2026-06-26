"""User service for managing user operations."""

from typing import List, Optional

from src.models.user import User
from src.services.base_service import BaseService


class UserService(BaseService[User]):
    """Service layer for user management operations."""

    def __init__(self):
        super().__init__()

    @property
    def count(self) -> int:
        """Get the total number of users."""
        return super().count

    def create_user(self, username: str, email: str, **kwargs) -> User:
        """Create a new user."""
        if not username:
            raise ValueError("Username cannot be empty")
        if not email:
            raise ValueError("Email cannot be empty")
        user = User(username=username, email=email, **kwargs)
        return self._add(username, user, entity_name="User")

    def get_user(self, username: str) -> Optional[User]:
        """Get a user by username."""
        return self._get(username)

    def get_all_users(self) -> List[User]:
        """Get all users."""
        return self._get_all()

    def update_user(self, username: str, **kwargs) -> Optional[User]:
        """Update user attributes.

        Raises:
            ValueError: If any key in kwargs is not a valid User attribute.
        """
        user = self._get(username)
        if user is None:
            return None
        invalid_keys = [key for key in kwargs if not hasattr(user, key)]
        if invalid_keys:
            raise ValueError(
                f"Invalid user attribute(s): {', '.join(invalid_keys)}"
            )
        for key, value in kwargs.items():
            setattr(user, key, value)
        return user

    def delete_user(self, username: str) -> bool:
        """Delete a user by username."""
        return self._delete(username)

    def search_users(self, query: str) -> List[User]:
        """Search users by username or email."""
        return self._search(
            query,
            lambda u: u.username,
            lambda u: u.email,
        )

    def get_active_users(self) -> List[User]:
        """Get all active users."""
        return self._filter(lambda u: u.is_active)

    def get_users_by_role(self, role: str) -> List[User]:
        """Get all users with a specific role."""
        return self._filter(lambda u: u.has_role(role))

    def deactivate_user(self, username: str) -> bool:
        """Deactivate a user account."""
        return self._lookup_and_act(username, lambda u: u.deactivate())

    def activate_user(self, username: str) -> bool:
        """Activate a user account."""
        return self._lookup_and_act(username, lambda u: u.activate())

    def assign_role(self, username: str, role: str) -> bool:
        """Assign a role to a user."""
        return self._lookup_and_act(username, lambda u: u.add_role(role))

    def revoke_role(self, username: str, role: str) -> bool:
        """Revoke a role from a user."""
        return self._lookup_and_act(username, lambda u: u.remove_role(role))
