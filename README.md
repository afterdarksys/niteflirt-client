# NiteFlirt CLI Client

A command-line interface client for NiteFlirt.com.

## ⚠️ Important Warning

This client uses reverse-engineered internal API endpoints from NiteFlirt.com. 
Use at your own risk as this may violate NiteFlirt's Terms of Service.

## Installation

```bash
pip install -e .
```

## Usage

### Login
```bash
nfcli login
```

### Mail Commands
```bash
nfcli mail list              # List all messages
nfcli mail list --unread     # List unread messages only
nfcli mail read <message-id> # Read a specific message
nfcli mail send <recipient> <subject> <message>
```

### Chat Commands
```bash
nfcli chat list                    # List all chats
nfcli chat open <chat-id>          # Open a chat
nfcli chat send <chat-id> <message>
```

### Blocklist Commands
```bash
nfcli blocklist show           # Show blocklist
nfcli blocklist add <user-id>  # Add user to blocklist
nfcli blocklist remove <user-id>
```

### Settings Commands
```bash
nfcli settings show                  # Show current settings
nfcli settings update <key> <value>  # Update a setting
nfcli settings password              # Change password
```

### Logout
```bash
nfcli logout
```

## Development

This is a POC (Proof of Concept) implementation. To use this client, you'll need to:

1. Inspect NiteFlirt's network requests in your browser's DevTools
2. Update the API endpoints in `nfclient/client.py`
3. Handle authentication tokens and session management

## License

MIT
