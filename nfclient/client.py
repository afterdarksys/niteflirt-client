"""NiteFlirt API client."""

import httpx
from typing import Optional, List, Dict, Any
from .models import Message, Chat, BlockedUser, UserSettings
from .config import save_session, load_session


class NiteFlirtClient:
    """Client for interacting with NiteFlirt's internal API."""
    
    BASE_URL = "https://www.niteflirt.com"
    
    def __init__(self):
        """Initialize the client."""
        self.client = httpx.Client(
            base_url=self.BASE_URL,
            follow_redirects=True,
            timeout=30.0,
            headers={
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
                "Accept": "application/json, text/plain, */*",
                "Accept-Language": "en-US,en;q=0.9",
            }
        )
        self._load_session()
    
    def _load_session(self):
        """Load saved session if available."""
        session_data = load_session()
        if session_data and "cookies" in session_data:
            for name, value in session_data["cookies"].items():
                self.client.cookies.set(name, value)
    
    def _save_session(self):
        """Save current session."""
        cookies = {name: value for name, value in self.client.cookies.items()}
        save_session({"cookies": cookies})
    
    def is_authenticated(self) -> bool:
        """Check if user is authenticated."""
        # Check if we have a session cookie
        return "p_session_id" in self.client.cookies
    
    def login(self, username: str, password: str) -> bool:
        """
        Authenticate with NiteFlirt.
        
        TODO: Update this method with actual login endpoint and payload format.
        You'll need to inspect the network requests in your browser DevTools.
        """
        # Placeholder - needs actual endpoint and payload format
        # Example structure (update based on actual API):
        # payload = {
        #     "username": username,
        #     "password": password,
        # }
        # response = self.client.post("/api/auth/login", json=payload)
        
        raise NotImplementedError(
            "Login endpoint needs to be reverse-engineered.\n"
            "Steps:\n"
            "1. Open browser DevTools (Network tab)\n"
            "2. Log in to NiteFlirt.com\n"
            "3. Find the login POST request\n"
            "4. Update this method with the correct endpoint and payload format"
        )
    
    def logout(self):
        """Log out and clear session."""
        try:
            # Try to call logout endpoint if it exists
            # self.client.post("/api/auth/logout")
            pass
        except Exception:
            pass
        finally:
            self.client.cookies.clear()
            from .config import clear_session
            clear_session()
    
    def get_messages(self, unread_only: bool = False) -> List[Message]:
        """
        Fetch list of messages.
        
        TODO: Update with actual API endpoint.
        """
        if not self.is_authenticated():
            raise ValueError("Not authenticated. Please login first.")
        
        # Placeholder - needs actual endpoint
        # Example:
        # params = {"unread": "true"} if unread_only else {}
        # response = self.client.get("/api/messages", params=params)
        # response.raise_for_status()
        # data = response.json()
        # return [Message(**msg) for msg in data["messages"]]
        
        raise NotImplementedError("Messages endpoint needs to be reverse-engineered")
    
    def get_message(self, message_id: str) -> Message:
        """
        Fetch a specific message.
        
        TODO: Update with actual API endpoint.
        """
        if not self.is_authenticated():
            raise ValueError("Not authenticated. Please login first.")
        
        raise NotImplementedError("Message detail endpoint needs to be reverse-engineered")
    
    def send_message(self, recipient: str, subject: str, body: str) -> bool:
        """
        Send a message.
        
        TODO: Update with actual API endpoint.
        """
        if not self.is_authenticated():
            raise ValueError("Not authenticated. Please login first.")
        
        raise NotImplementedError("Send message endpoint needs to be reverse-engineered")
    
    def get_chats(self) -> List[Chat]:
        """
        Fetch list of chats.
        
        TODO: Update with actual API endpoint.
        """
        if not self.is_authenticated():
            raise ValueError("Not authenticated. Please login first.")
        
        raise NotImplementedError("Chats endpoint needs to be reverse-engineered")
    
    def send_chat_message(self, chat_id: str, message: str) -> bool:
        """
        Send a chat message.
        
        TODO: Update with actual API endpoint.
        """
        if not self.is_authenticated():
            raise ValueError("Not authenticated. Please login first.")
        
        raise NotImplementedError("Send chat message endpoint needs to be reverse-engineered")
    
    def get_blocklist(self) -> List[BlockedUser]:
        """
        Fetch blocklist.
        
        TODO: Update with actual API endpoint.
        """
        if not self.is_authenticated():
            raise ValueError("Not authenticated. Please login first.")
        
        raise NotImplementedError("Blocklist endpoint needs to be reverse-engineered")
    
    def add_to_blocklist(self, user_id: str) -> bool:
        """
        Add user to blocklist.
        
        TODO: Update with actual API endpoint.
        """
        if not self.is_authenticated():
            raise ValueError("Not authenticated. Please login first.")
        
        raise NotImplementedError("Add to blocklist endpoint needs to be reverse-engineered")
    
    def remove_from_blocklist(self, user_id: str) -> bool:
        """
        Remove user from blocklist.
        
        TODO: Update with actual API endpoint.
        """
        if not self.is_authenticated():
            raise ValueError("Not authenticated. Please login first.")
        
        raise NotImplementedError("Remove from blocklist endpoint needs to be reverse-engineered")
    
    def get_settings(self) -> UserSettings:
        """
        Fetch user settings.
        
        TODO: Update with actual API endpoint.
        """
        if not self.is_authenticated():
            raise ValueError("Not authenticated. Please login first.")
        
        raise NotImplementedError("Settings endpoint needs to be reverse-engineered")
    
    def update_settings(self, settings: Dict[str, Any]) -> bool:
        """
        Update user settings.
        
        TODO: Update with actual API endpoint.
        """
        if not self.is_authenticated():
            raise ValueError("Not authenticated. Please login first.")
        
        raise NotImplementedError("Update settings endpoint needs to be reverse-engineered")
    
    def change_password(self, old_password: str, new_password: str) -> bool:
        """
        Change password.
        
        TODO: Update with actual API endpoint.
        """
        if not self.is_authenticated():
            raise ValueError("Not authenticated. Please login first.")
        
        raise NotImplementedError("Change password endpoint needs to be reverse-engineered")
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, *args):
        """Context manager exit."""
        self.client.close()
