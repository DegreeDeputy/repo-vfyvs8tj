"""User service for managing user operations."""

from typing import Dict, List, Optional

from src.models.user import User


class UserService:
    """Service layer for user management operations."""

    def __init__(self):
        self._users: Dict[str, User] = {}

    @property
    def count(self) -> int:
        """Get the total number of users."""
        return len(self._users)

    def create_user(self, username: str, email: str, **kwargs) -> User:
        """Create a new user."""
        if not username:
            raise ValueError("Username cannot be empty")
        if not email:
            raise ValueError("Email cannot be empty")
        if username in self._users:
            raise ValueError(f"User '{username}' already exists")
        user = User(username=username, email=email, **kwargs)
        self._users[username] = user
        return user

    def get_user(self, username: str) -> Optional[User]:
        """Get a user by username."""
        return self._users.get(username)

    def get_all_users(self) -> List[User]:
        """Get all users."""
        return list(self._users.values())

    def update_user(self, username: str, **kwargs) -> Optional[User]:
        """Update user attributes."""
        user = self._users.get(username)
        if user is None:
            return None
        for key, value in kwargs.items():
            if hasattr(user, key):
                setattr(user, key, value)
        return user

    def delete_user(self, username: str) -> bool:
        """Delete a user by username."""
        if username in self._users:
            del self._users[username]
            return True
        return False

    def search_users(self, query: str) -> List[User]:
        """Search users by username or email."""
        query_lower = query.lower()
        return [
            user
            for user in self._users.values()
            if query_lower in user.username.lower()
            or query_lower in user.email.lower()
        ]

    def get_active_users(self) -> List[User]:
        """Get all active users."""
        return [user for user in self._users.values() if user.is_active]

    def get_users_by_role(self, role: str) -> List[User]:
        """Get all users with a specific role."""
        return [user for user in self._users.values() if user.has_role(role)]

    def deactivate_user(self, username: str) -> bool:
        """Deactivate a user account."""
        user = self._users.get(username)
        if user is None:
            return False
        user.deactivate()
        return True

    def activate_user(self, username: str) -> bool:
        """Activate a user account."""
        user = self._users.get(username)
        if user is None:
            return False
        user.activate()
        return True

    def assign_role(self, username: str, role: str) -> bool:
        """Assign a role to a user."""
        user = self._users.get(username)
        if user is None:
            return False
        user.add_role(role)
        return True

    def revoke_role(self, username: str, role: str) -> bool:
        """Revoke a role from a user."""
        user = self._users.get(username)
        if user is None:
            return False
        user.remove_role(role)
        return True
