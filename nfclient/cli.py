"""CLI application for NiteFlirt client."""

import typer
from typing import Optional
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, Confirm
from getpass import getpass

from .client import NiteFlirtClient

app = typer.Typer(help="NiteFlirt CLI Client")
console = Console()

# Command groups
mail_app = typer.Typer(help="Mail commands")
chat_app = typer.Typer(help="Chat commands")
blocklist_app = typer.Typer(help="Blocklist management")
settings_app = typer.Typer(help="Settings management")

app.add_typer(mail_app, name="mail")
app.add_typer(chat_app, name="chat")
app.add_typer(blocklist_app, name="blocklist")
app.add_typer(settings_app, name="settings")


def get_client() -> NiteFlirtClient:
    """Get an initialized client."""
    return NiteFlirtClient()


@app.command()
def login():
    """Log in to NiteFlirt."""
    console.print("[bold blue]NiteFlirt Login[/bold blue]")
    console.print()
    
    username = Prompt.ask("Username/Email")
    password = getpass("Password: ")
    
    try:
        with get_client() as client:
            client.login(username, password)
            console.print("[green]✓[/green] Login successful!")
    except NotImplementedError as e:
        console.print(f"[yellow]⚠[/yellow] {e}")
        console.print()
        console.print("[dim]To implement login:[/dim]")
        console.print("1. Open NiteFlirt.com in your browser")
        console.print("2. Open DevTools (F12) → Network tab")
        console.print("3. Log in and find the login POST request")
        console.print("4. Update [cyan]nfclient/client.py[/cyan] with the endpoint details")
    except Exception as e:
        console.print(f"[red]✗[/red] Login failed: {e}")


@app.command()
def logout():
    """Log out from NiteFlirt."""
    with get_client() as client:
        client.logout()
    console.print("[green]✓[/green] Logged out successfully")


# Mail commands
@mail_app.command("list")
def mail_list(unread: bool = typer.Option(False, "--unread", help="Show only unread messages")):
    """List all messages."""
    try:
        with get_client() as client:
            if not client.is_authenticated():
                console.print("[red]✗[/red] Not authenticated. Run: [cyan]nfcli login[/cyan]")
                raise typer.Exit(1)
            
            messages = client.get_messages(unread_only=unread)
            
            if not messages:
                console.print("[yellow]No messages found[/yellow]")
                return
            
            table = Table(title="Messages")
            table.add_column("ID", style="cyan")
            table.add_column("From", style="green")
            table.add_column("Subject", style="white")
            table.add_column("Date", style="dim")
            table.add_column("Status", style="yellow")
            
            for msg in messages:
                status = "📖 Read" if msg.is_read else "📧 Unread"
                table.add_row(
                    msg.id,
                    msg.sender,
                    msg.subject,
                    str(msg.timestamp) if msg.timestamp else "-",
                    status
                )
            
            console.print(table)
    except NotImplementedError as e:
        console.print(f"[yellow]⚠[/yellow] Feature not yet implemented")
        console.print("[dim]Update the get_messages() method in client.py[/dim]")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {e}")


@mail_app.command("read")
def mail_read(message_id: str):
    """Read a specific message."""
    try:
        with get_client() as client:
            if not client.is_authenticated():
                console.print("[red]✗[/red] Not authenticated. Run: [cyan]nfcli login[/cyan]")
                raise typer.Exit(1)
            
            message = client.get_message(message_id)
            
            console.print()
            console.print(f"[bold]From:[/bold] {message.sender}")
            console.print(f"[bold]Subject:[/bold] {message.subject}")
            if message.timestamp:
                console.print(f"[bold]Date:[/bold] {message.timestamp}")
            console.print()
            console.print(message.body or message.preview or "[dim]No content[/dim]")
            console.print()
    except NotImplementedError:
        console.print(f"[yellow]⚠[/yellow] Feature not yet implemented")
        console.print("[dim]Update the get_message() method in client.py[/dim]")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {e}")


@mail_app.command("send")
def mail_send(recipient: str, subject: str, message: str):
    """Send a message."""
    try:
        with get_client() as client:
            if not client.is_authenticated():
                console.print("[red]✗[/red] Not authenticated. Run: [cyan]nfcli login[/cyan]")
                raise typer.Exit(1)
            
            if Confirm.ask(f"Send message to {recipient}?"):
                client.send_message(recipient, subject, message)
                console.print("[green]✓[/green] Message sent successfully")
    except NotImplementedError:
        console.print(f"[yellow]⚠[/yellow] Feature not yet implemented")
        console.print("[dim]Update the send_message() method in client.py[/dim]")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {e}")


# Chat commands
@chat_app.command("list")
def chat_list():
    """List all chats."""
    try:
        with get_client() as client:
            if not client.is_authenticated():
                console.print("[red]✗[/red] Not authenticated. Run: [cyan]nfcli login[/cyan]")
                raise typer.Exit(1)
            
            chats = client.get_chats()
            
            if not chats:
                console.print("[yellow]No chats found[/yellow]")
                return
            
            table = Table(title="Chats")
            table.add_column("ID", style="cyan")
            table.add_column("Participant", style="green")
            table.add_column("Last Message", style="white")
            table.add_column("Unread", style="yellow")
            
            for chat in chats:
                table.add_row(
                    chat.id,
                    chat.participant,
                    chat.last_message or "-",
                    str(chat.unread_count) if chat.unread_count > 0 else "-"
                )
            
            console.print(table)
    except NotImplementedError:
        console.print(f"[yellow]⚠[/yellow] Feature not yet implemented")
        console.print("[dim]Update the get_chats() method in client.py[/dim]")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {e}")


@chat_app.command("send")
def chat_send(chat_id: str, message: str):
    """Send a chat message."""
    try:
        with get_client() as client:
            if not client.is_authenticated():
                console.print("[red]✗[/red] Not authenticated. Run: [cyan]nfcli login[/cyan]")
                raise typer.Exit(1)
            
            client.send_chat_message(chat_id, message)
            console.print("[green]✓[/green] Message sent")
    except NotImplementedError:
        console.print(f"[yellow]⚠[/yellow] Feature not yet implemented")
        console.print("[dim]Update the send_chat_message() method in client.py[/dim]")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {e}")


# Blocklist commands
@blocklist_app.command("show")
def blocklist_show():
    """Show current blocklist."""
    try:
        with get_client() as client:
            if not client.is_authenticated():
                console.print("[red]✗[/red] Not authenticated. Run: [cyan]nfcli login[/cyan]")
                raise typer.Exit(1)
            
            blocked_users = client.get_blocklist()
            
            if not blocked_users:
                console.print("[yellow]Blocklist is empty[/yellow]")
                return
            
            table = Table(title="Blocked Users")
            table.add_column("ID", style="cyan")
            table.add_column("Username", style="red")
            table.add_column("Blocked At", style="dim")
            
            for user in blocked_users:
                table.add_row(
                    user.id,
                    user.username,
                    str(user.blocked_at) if user.blocked_at else "-"
                )
            
            console.print(table)
    except NotImplementedError:
        console.print(f"[yellow]⚠[/yellow] Feature not yet implemented")
        console.print("[dim]Update the get_blocklist() method in client.py[/dim]")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {e}")


@blocklist_app.command("add")
def blocklist_add(user_id: str):
    """Add user to blocklist."""
    try:
        with get_client() as client:
            if not client.is_authenticated():
                console.print("[red]✗[/red] Not authenticated. Run: [cyan]nfcli login[/cyan]")
                raise typer.Exit(1)
            
            if Confirm.ask(f"Block user {user_id}?"):
                client.add_to_blocklist(user_id)
                console.print(f"[green]✓[/green] User {user_id} added to blocklist")
    except NotImplementedError:
        console.print(f"[yellow]⚠[/yellow] Feature not yet implemented")
        console.print("[dim]Update the add_to_blocklist() method in client.py[/dim]")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {e}")


@blocklist_app.command("remove")
def blocklist_remove(user_id: str):
    """Remove user from blocklist."""
    try:
        with get_client() as client:
            if not client.is_authenticated():
                console.print("[red]✗[/red] Not authenticated. Run: [cyan]nfcli login[/cyan]")
                raise typer.Exit(1)
            
            if Confirm.ask(f"Unblock user {user_id}?"):
                client.remove_from_blocklist(user_id)
                console.print(f"[green]✓[/green] User {user_id} removed from blocklist")
    except NotImplementedError:
        console.print(f"[yellow]⚠[/yellow] Feature not yet implemented")
        console.print("[dim]Update the remove_from_blocklist() method in client.py[/dim]")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {e}")


# Settings commands
@settings_app.command("show")
def settings_show():
    """Show current settings."""
    try:
        with get_client() as client:
            if not client.is_authenticated():
                console.print("[red]✗[/red] Not authenticated. Run: [cyan]nfcli login[/cyan]")
                raise typer.Exit(1)
            
            settings = client.get_settings()
            
            console.print("[bold]Current Settings:[/bold]")
            console.print(f"Email: {settings.email or 'Not set'}")
            console.print(f"Notifications: {'Enabled' if settings.notifications_enabled else 'Disabled'}")
    except NotImplementedError:
        console.print(f"[yellow]⚠[/yellow] Feature not yet implemented")
        console.print("[dim]Update the get_settings() method in client.py[/dim]")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {e}")


@settings_app.command("password")
def settings_password():
    """Change password."""
    try:
        with get_client() as client:
            if not client.is_authenticated():
                console.print("[red]✗[/red] Not authenticated. Run: [cyan]nfcli login[/cyan]")
                raise typer.Exit(1)
            
            old_password = getpass("Current password: ")
            new_password = getpass("New password: ")
            confirm_password = getpass("Confirm new password: ")
            
            if new_password != confirm_password:
                console.print("[red]✗[/red] Passwords don't match")
                raise typer.Exit(1)
            
            client.change_password(old_password, new_password)
            console.print("[green]✓[/green] Password changed successfully")
    except NotImplementedError:
        console.print(f"[yellow]⚠[/yellow] Feature not yet implemented")
        console.print("[dim]Update the change_password() method in client.py[/dim]")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {e}")


if __name__ == "__main__":
    app()
