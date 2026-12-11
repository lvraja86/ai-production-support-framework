"""
Microsoft 365 / Outlook Calendar API Integration (User Authentication)
Simple Python script to create calendar events using Microsoft Graph API
with USER authentication (no admin access required)

Prerequisites:
1. Install required packages: pip install msal requests
2. Register an app in Azure AD (any user can do this):
   - Go to https://portal.azure.com/#blade/Microsoft_AAD_RegisteredApps/ApplicationsListBlade
   - Click "New registration"
   - Name: "Outlook Calendar Integration"
   - Supported account types: "Accounts in any organizational directory (Any Azure AD directory - Multitenant)"
   - Redirect URI: Web > https://login.microsoftonline.com/common/oauth2/nativeclient
   - Click "Register"
3. Get the following from your app registration:
   - Application (client) ID
   - Directory (tenant) ID
4. Grant API permissions (USER CONSENT - no admin needed):
   - Go to "API permissions" in your app
   - Click "Add a permission" > "Microsoft Graph"
   - Select "Delegated permissions" (NOT Application permissions)
   - Search for and select: "Calendars.ReadWrite"
   - Click "Add permissions"
   - Click "Grant admin consent" - if this fails, that's OK!
   - The script will prompt you to consent on first run

Usage:
1. Set your credentials in the config section below
2. Run: python outlook_calendar_user_auth.py
3. A browser window will open - login with your employee credentials
4. Grant permission when prompted
5. Follow the interactive prompts to create events

IMPORTANT: This script authenticates as YOU (the user), not as a service account.
It will create events in YOUR calendar using YOUR permissions.
"""

import msal
import requests
import json
import webbrowser
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
import sys

# ============================================
# CONFIGURATION - Update these values
# ============================================
CLIENT_ID = "YOUR_CLIENT_ID_HERE"  # Your Azure AD app client ID
TENANT_ID = "YOUR_TENANT_ID_HERE"  # Your Azure AD tenant ID
AUTHORITY = f"https://login.microsoftonline.com/{TENANT_ID}"
SCOPE = ["https://graph.microsoft.com/Calendars.ReadWrite"]
REDIRECT_URI = "https://login.microsoftonline.com/common/oauth2/nativeclient"

# ============================================
# AUTHENTICATION (User Flow)
# ============================================
def get_access_token_user_flow() -> str:
    """
    Authenticate with Microsoft Graph API using user authentication flow.
    This opens a browser window for the user to login and consent.
    Returns the access token.
    """
    # Create a public client application (no client secret needed)
    app = msal.PublicClientApplication(
        client_id=CLIENT_ID,
        authority=AUTHORITY
    )
    
    # Try to get token from cache first
    accounts = app.get_accounts()
    if accounts:
        result = app.acquire_token_silent(SCOPE, account=accounts[0])
        if result and "access_token" in result:
            return result["access_token"]
    
    # No token in cache, initiate interactive login
    print("\n=== Authentication Required ===")
    print("A browser window will open for you to login.")
    print("Please login with your employee credentials and grant permission.\n")
    
    # The flow will open a browser window
    result = app.acquire_token_interactive(
        scopes=SCOPE,
        redirect_uri=REDIRECT_URI,
        prompt="select_account"  # Show account selection
    )
    
    if "access_token" in result:
        print("\n✓ Authentication successful!")
        return result["access_token"]
    else:
        error = result.get("error", "Unknown error")
        description = result.get("error_description", error)
        raise Exception(f"Authentication failed: {error} - {description}")

# ============================================
# CALENDAR API FUNCTIONS
# ============================================
def create_calendar_event(
    access_token: str,
    subject: str,
    start_datetime: str,
    end_datetime: str,
    body: Optional[str] = None,
    location: Optional[str] = None,
    attendees: Optional[list] = None,
    is_online_meeting: bool = False
) -> Dict[str, Any]:
    """
    Create a calendar event in the user's primary calendar.
    
    Args:
        access_token: Microsoft Graph API access token
        subject: Event title
        start_datetime: Start time in ISO format (e.g., "2026-11-04T10:00:00")
        end_datetime: End time in ISO format (e.g., "2026-11-04T11:00:00")
        body: Event description (optional)
        location: Physical location (optional)
        attendees: List of email addresses (optional)
        is_online_meeting: Whether to create as Teams meeting (optional)
    
    Returns:
        API response as dictionary
    """
    # Build event payload
    event_data = {
        "subject": subject,
        "start": {
            "dateTime": start_datetime,
            "timeZone": "UTC"
        },
        "end": {
            "dateTime": end_datetime,
            "timeZone": "UTC"
        },
        "isOnlineMeeting": is_online_meeting
    }
    
    if body:
        event_data["body"] = {
            "contentType": "HTML",
            "content": body
        }
    
    if location:
        event_data["location"] = {
            "displayName": location
        }
    
    if attendees:
        event_data["attendees"] = [
            {
                "emailAddress": {
                    "address": email,
                    "name": email.split("@")[0]
                },
                "type": "required"
            }
            for email in attendees
        ]
    
    # Make API call
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    endpoint = "https://graph.microsoft.com/v1.0/me/events"
    response = requests.post(endpoint, headers=headers, json=event_data)
    
    if response.status_code == 201:
        return response.json()
    else:
        raise Exception(f"Failed to create event: {response.status_code} - {response.text}")

def list_calendar_events(access_token: str, limit: int = 10) -> Dict[str, Any]:
    """
    List upcoming calendar events.
    
    Args:
        access_token: Microsoft Graph API access token
        limit: Maximum number of events to return
    
    Returns:
        API response as dictionary
    """
    headers = {
        "Authorization": f"Bearer {access_token}"
    }
    
    endpoint = f"https://graph.microsoft.com/v1.0/me/events?$top={limit}&$orderby=start/dateTime"
    response = requests.get(endpoint, headers=headers)
    
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"Failed to list events: {response.status_code} - {response.text}")

# ============================================
# UTILITY FUNCTIONS
# ============================================
def format_datetime_for_api(dt: datetime) -> str:
    """Convert datetime to ISO format required by Graph API."""
    return dt.strftime("%Y-%m-%dT%H:%M:%S")

def parse_datetime_input(prompt: str) -> datetime:
    """Parse datetime input from user."""
    while True:
        try:
            date_str = input(f"{prompt} (YYYY-MM-DD HH:MM): ")
            return datetime.strptime(date_str, "%Y-%m-%d %H:%M")
        except ValueError:
            print("Invalid format. Please use YYYY-MM-DD HH:MM (e.g., 2026-11-04 10:00)")

# ============================================
# INTERACTIVE MODE
# ============================================
def interactive_create_event():
    """Interactive mode to create a calendar event."""
    print("\n=== Create Calendar Event ===\n")
    
    try:
        # Get access token (user will be prompted to login in browser)
        access_token = get_access_token_user_flow()
        
        # Collect event details
        subject = input("Event subject: ")
        
        print("\nEvent start time:")
        start_dt = parse_datetime_input("Start")
        
        print("\nEvent end time:")
        end_dt = parse_datetime_input("End")
        
        body = input("\nEvent description (optional, press Enter to skip): ") or None
        location = input("Location (optional, press Enter to skip): ") or None
        
        attendees_input = input("Attendees (comma-separated emails, optional, press Enter to skip): ")
        attendees = [email.strip() for email in attendees_input.split(",")] if attendees_input else None
        
        is_online = input("Create as Teams meeting? (y/n, default n): ").lower() == "y"
        
        # Create event
        print("\nCreating event...")
        result = create_calendar_event(
            access_token=access_token,
            subject=subject,
            start_datetime=format_datetime_for_api(start_dt),
            end_datetime=format_datetime_for_api(end_dt),
            body=body,
            location=location,
            attendees=attendees,
            is_online_meeting=is_online
        )
        
        print("\n✓ Event created successfully!")
        print(f"  Subject: {result['subject']}")
        print(f"  Start: {result['start']['dateTime']}")
        print(f"  End: {result['end']['dateTime']}")
        print(f"  ID: {result['id']}")
        
        if is_online and "onlineMeeting" in result:
            print(f"  Teams Link: {result['onlineMeeting']['joinUrl']}")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")

def interactive_list_events():
    """Interactive mode to list calendar events."""
    print("\n=== List Upcoming Events ===\n")
    
    try:
        access_token = get_access_token_user_flow()
        result = list_calendar_events(access_token, limit=10)
        
        if not result.get("value"):
            print("No upcoming events found.")
            return
        
        print(f"\nFound {len(result['value'])} upcoming events:\n")
        for event in result["value"]:
            print(f"  Subject: {event['subject']}")
            print(f"  Start: {event['start']['dateTime']}")
            print(f"  End: {event['end']['dateTime']}")
            if "location" in event and event["location"]:
                print(f"  Location: {event['location']['displayName']}")
            print(f"  ID: {event['id']}")
            print()
        
    except Exception as e:
        print(f"\n✗ Error: {e}")

# ============================================
# PROGRAMMATIC USAGE EXAMPLE
# ============================================
def example_programmatic_usage():
    """
    Example of programmatic usage without interactive prompts.
    The first call will prompt for login, subsequent calls use cached token.
    """
    # try:
    #     access_token = get_access_token_user_flow()
    #     
    #     # Create a simple event
    #     result = create_calendar_event(
    #         access_token=access_token,
    #         subject="Team Standup",
    #         start_datetime=format_datetime_for_api(datetime.now() + timedelta(days=1, hours=10)),
    #         end_datetime=format_datetime_for_api(datetime.now() + timedelta(days=1, hours=10, minutes=30)),
    #         body="Daily team standup meeting",
    #         location="Conference Room A",
    #         attendees=["user1@example.com", "user2@example.com"],
    #         is_online_meeting=True
    #     )
    #     print(f"Event created: {result['id']}")
    #     
    # except Exception as e:
    #     print(f"Error: {e}")
    pass

# ============================================
# MAIN
# ============================================
if __name__ == "__main__":
    print("Microsoft 365 Calendar API Integration (User Authentication)")
    print("=" * 60)
    
    # Check if credentials are configured
    if CLIENT_ID == "YOUR_CLIENT_ID_HERE":
        print("\n⚠ Please configure your credentials in the script:")
        print("  - CLIENT_ID")
        print("  - TENANT_ID")
        print("\nSee the script header for setup instructions.")
        print("\nNOTE: This version uses USER authentication - no admin access needed!")
        print("Any user can register the app in Azure AD.")
        exit(1)
    
    # Main menu
    while True:
        print("\nSelect an option:")
        print("1. Create calendar event")
        print("2. List upcoming events")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ")
        
        if choice == "1":
            interactive_create_event()
        elif choice == "2":
            interactive_list_events()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
