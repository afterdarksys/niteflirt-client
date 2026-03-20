"""Data models for NiteFlirt client."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class Message(BaseModel):
    """Email message model."""
    id: str
    sender: str
    subject: str
    preview: Optional[str] = None
    body: Optional[str] = None
    timestamp: Optional[datetime] = None
    is_read: bool = False


class Chat(BaseModel):
    """Chat conversation model."""
    id: str
    participant: str
    last_message: Optional[str] = None
    timestamp: Optional[datetime] = None
    unread_count: int = 0


class BlockedUser(BaseModel):
    """Blocked user model."""
    id: str
    username: str
    blocked_at: Optional[datetime] = None


class UserSettings(BaseModel):
    """User settings model."""
    email: Optional[str] = None
    notifications_enabled: bool = True
    # Add more settings as discovered from API
