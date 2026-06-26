"""User model for representing user entities."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

from src.utils.collections import add_unique, remove_if_present
from src.utils.serialization import parse_datetime


@dataclass
class User:
    """Represents a user in the system."""

    username: str
    email: str
    first_name: str = ""
    last_name: str = ""
    is_active: bool = True
    created_at: datetime = field(default_factory=datetime.now)
    roles: List[str] = field(default_factory=list)

    @property
    def full_name(self) -> str:
        """Get the user's full name."""
        parts = [self.first_name, self.last_name]
        return " ".join(p for p in parts if p).strip()

    @property
    def display_name(self) -> str:
        """Get a display name (full name if available, otherwise username)."""
        return self.full_name or self.username

    def has_role(self, role: str) -> bool:
        """Check if the user has a specific role."""
        return role in self.roles

    def add_role(self, role: str) -> None:
        """Add a role to the user."""
        add_unique(self.roles, role)

    def remove_role(self, role: str) -> None:
        """Remove a role from the user."""
        remove_if_present(self.roles, role)

    def deactivate(self) -> None:
        """Deactivate the user account."""
        self.is_active = False

    def activate(self) -> None:
        """Activate the user account."""
        self.is_active = True

    def to_dict(self) -> dict:
        """Serialize the user to a dictionary."""
        return {
            "username": self.username,
            "email": self.email,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "is_active": self.is_active,
            "created_at": self.created_at.isoformat(),
            "roles": self.roles,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        """Create a User from a dictionary.

        Raises:
            KeyError: If required keys ('username', 'email') are missing.
        """
        missing = [k for k in ("username", "email") if k not in data]
        if missing:
            raise KeyError(
                f"Missing required key(s) for User: {', '.join(missing)}"
            )
        return cls(
            username=data["username"],
            email=data["email"],
            first_name=data.get("first_name", ""),
            last_name=data.get("last_name", ""),
            is_active=data.get("is_active", True),
            created_at=parse_datetime(data.get("created_at")),
            roles=data.get("roles", []),
        )
