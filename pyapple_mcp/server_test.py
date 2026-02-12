#!/usr/bin/env python3
"""
PyApple MCP Server - Test Version for Non-macOS Platforms

Modified to allow tool registration testing on non-macOS platforms.
All tools will return mock responses indicating macOS is required.
"""

import asyncio
import logging
import sys
from typing import Any, Dict, List

from mcp.server.fastmcp import FastMCP

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler(sys.stderr)],
)

logger = logging.getLogger(__name__)

# Create the FastMCP server
app = FastMCP(
    "PyApple MCP Tools",
    dependencies=[
        "httpx>=0.25.0",
        "beautifulsoup4>=4.12.0",
    ],
)

# Mock message for non-macOS platforms
MACOS_REQUIRED_MSG = "This tool requires macOS to function properly. The PyApple MCP server is designed specifically for macOS systems and relies on Apple's native frameworks and applications."

# Tool: Contacts
@app.tool()
def contacts(
    operation: str = "search",
    name: str = None,
    first_name: str = None,
    last_name: str = None,
    phone: str = None,
    email: str = None,
) -> str:
    """
    Search, add, and manage contacts in Apple Contacts app.

    Args:
        operation: Operation to perform: 'search', 'add', or 'delete' 
            (default: 'search')
        name: Name to search for (optional - if not provided, returns all contacts)
        first_name: First name for new contact (required for add operation)
        last_name: Last name for new contact (optional for add operation)
        phone: Phone number for new contact (optional for add operation)
        email: Email address for new contact (optional for add operation)

    Returns:
        String containing contact information or operation result
    """
    return MACOS_REQUIRED_MSG

# Tool: Notes
@app.tool()
def notes(
    operation: str,
    search_text: str = None,
    title: str = None,
    body: str = None,
    folder_name: str = "Claude",
) -> str:
    """
    Search, retrieve, create, and delete notes in Apple Notes app.

    Args:
        operation: Operation to perform: 'search', 'list', 'view', 'create', or 'delete'
        search_text: Text to search for in notes (required for search, view, and delete operations)
        title: Title of the note to create (required for create operation)
        body: Content of the note to create (required for create operation)
        folder_name: Name of the folder to create the note in (optional for create, defaults to 'Claude')

    Returns:
        String containing notes information or operation result
    """
    return MACOS_REQUIRED_MSG

# Tool: Messages
@app.tool()
def messages(
    operation: str,
    phone_number: str = None,
    message: str = None,
    limit: int = 10,
    scheduled_time: str = None,
) -> str:
    """
    Interact with Apple Messages app - send, read, schedule messages and check unread messages.

    Args:
        operation: Operation to perform: 'send', 'read', 'schedule', or 'unread'
        phone_number: Phone number for send, read, and schedule operations
        message: Message to send (required for send and schedule operations)
        limit: Number of messages to read (optional, for read and unread operations)
        scheduled_time: ISO string of when to send message (required for schedule operation)

    Returns:
        String containing operation result or message content
    """
    return MACOS_REQUIRED_MSG

# Tool: Mail
@app.tool()
def mail(
    operation: str,
    account: str = None,
    mailbox: str = None,
    limit: int = 10,
    search_term: str = None,
    to: str = None,
    subject: str = None,
    body: str = None,
    cc: str = None,
    bcc: str = None,
    full_content: bool = False,
    search_range: int = None,
    mark_read: bool = False,
) -> str:
    """
    Interact with Apple Mail app - read unread emails, search emails, and send emails.
    Optimized for performance by accessing local Mail database directly.
    Searches all accounts by default when no account is specified.

    Args:
        operation: Operation to perform: 'unread', 'search', 'send', 'mailboxes', or 'accounts'
        account: Email account to use (optional, searches all accounts if not specified)
        mailbox: Mailbox to use (optional)
        limit: Number of emails to retrieve (optional, for unread and search operations)
        search_term: Text to search for in emails (required for search operation)
        to: Recipient email address (required for send operation)
        subject: Email subject (required for send operation)
        body: Email body content (required for send operation)
        cc: CC email address (optional for send operation)
        bcc: BCC email address (optional for send operation)
        full_content: If True, return full email content without truncation (default: False)
        search_range: Number of recent messages to search through per inbox (optional, ignored for database method)
        mark_read: If True, mark retrieved unread emails as read (default: False, only for unread operation)

    Returns:
        String containing email information or operation result
    """
    return MACOS_REQUIRED_MSG

# Tool: Reminders
@app.tool()
def reminders(
    operation: str,
    search_text: str = None,
    name: str = None,
    list_name: str = None,
    list_id: str = None,
    props: List[str] = None,
    notes: str = None,
    due_date: str = None,
    show_completed: bool = False,
) -> str:
    """
    Search, create, and open reminders in Apple Reminders app.
    
    Args:
        operation: Operation to perform: 'list', 'search', 'open', 'create', or 'listById'
        search_text: Text to search for in reminders (required for search and open operations)
        name: Name of the reminder to create (required for create operation)
        list_name: Name of the list to create reminder in (optional for create operation)
        list_id: ID of the list to get reminders from (required for listById operation)
        props: Properties to include in reminders (optional for listById operation)
        notes: Additional notes for reminder (optional for create operation)
        due_date: Due date for reminder in ISO format (optional for create operation)
        show_completed: Whether to show completed reminders (default: False, shows only incomplete)
    
    Returns:
        String containing reminder information or operation result
    """
    return MACOS_REQUIRED_MSG

# Tool: Calendar
@app.tool()
def calendar(
    operation: str,
    search_text: str = None,
    event_id: str = None,
    limit: int = 10,
    from_date: str = None,
    to_date: str = None,
    title: str = None,
    start_date: str = None,
    end_date: str = None,
    location: str = None,
    notes: str = None,
    is_all_day: bool = False,
    calendar_name: str = None,
    target_calendar_name: str = None,
    invitees: List[str] = None,
) -> str:
    """
    Search, create, delete, move, and open calendar events in Apple Calendar app.
    
    Args:
        operation: Operation to perform: 'search', 'open', 'list', 'create', 'delete', 'move', or 'calendars'
        search_text: Text to search for in event titles, locations, and notes (required for search)
        event_id: ID of the event to open, delete, or move (required for open, delete, and move operations)
        limit: Number of events to retrieve (optional, default 10)
        from_date: Start date for search range in ISO format (optional, default is today)
        to_date: End date for search range in ISO format (optional)
        title: Title of the event to create (required for create operation)
        start_date: Start date/time of the event in ISO format (required for create)
        end_date: End date/time of the event in ISO format (required for create)
        location: Location of the event (optional for create operation)
        notes: Additional notes for the event (optional for create operation)
        is_all_day: Whether the event is an all-day event (optional, default False)
        calendar_name: Name of the calendar to create event in or filter by (optional)
        target_calendar_name: Name of the calendar to move event to (required for move operation)
        invitees: List of email addresses to invite to the event (optional for create operation)
    
    Returns:
        String containing calendar information or operation result
    """
    return MACOS_REQUIRED_MSG

# Tool: Maps
@app.tool()
def maps(
    operation: str,
    query: str = None,
    limit: int = 5,
    name: str = None,
    address: str = None,
    from_address: str = None,
    to_address: str = None,
    transport_type: str = "driving",
    guide_name: str = None,
) -> str:
    """
    Search locations, manage guides, save favorites, and get directions using Apple Maps.
    
    Args:
        operation: Operation to perform
        query: Search query for locations (required for search)
        limit: Maximum number of results to return (optional for search)
        name: Name of the location (required for save and pin)
        address: Address of the location (required for save, pin, addToGuide)
        from_address: Starting address for directions (required for directions)
        to_address: Destination address for directions (required for directions)
        transport_type: Type of transport to use (optional for directions)
        guide_name: Name of the guide (required for createGuide and addToGuide)
    
    Returns:
        String containing maps information or operation result
    """
    return MACOS_REQUIRED_MSG

# Tool: Web Search
@app.tool()
def web_search(query: str) -> str:
    """
    Search the web using DuckDuckGo and retrieve content from search results.
    
    Args:
        query: Search query to look up
    
    Returns:
        String containing search results with titles, URLs, and content snippets
    """
    return MACOS_REQUIRED_MSG

def main() -> None:
    """Main entry point for the server."""
    logger.info("Starting PyApple MCP Server (Test Mode)...")
    logger.info("Note: This is a test version for non-macOS platforms. All tools will return mock responses.")
    
    try:
        app.run()
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Server error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()