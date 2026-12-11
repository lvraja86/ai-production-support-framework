# Microsoft 365 Calendar API Integration (User Authentication)

Simple Python script to create and manage calendar events using Microsoft Graph API with **USER authentication** - no Azure AD administrator access required!

## Key Difference from Admin Version

| Feature | Admin Version | User Version (This One) |
|---------|---------------|--------------------------|
| Authentication | Client credentials (service account) | User credentials (your login) |
| Admin Access Required | YES | NO |
| App Registration | Needs admin permissions | Any user can register |
| Permission Consent | Admin consent required | User consent (you grant it) |
| Scope | Acts as service account | Acts as YOU (your calendar) |
| Use Case | Background jobs, automation | Personal automation, scripts |

## Prerequisites

1. **Python 3.7+** installed
2. **Company email/credentials** (your standard login)
3. **Ability to access Azure Portal** (most users can register apps)

## Setup Instructions (5 Minutes)

### Step 1: Install Required Packages

```bash
pip install msal requests
```

Or use the requirements file:
```bash
pip install -r requirements-calendar.txt
```

### Step 2: Register an App in Azure AD (Any User Can Do This!)

1. Go to [Azure Portal - App Registrations](https://portal.azure.com/#blade/Microsoft_AAD_RegisteredApps/ApplicationsListBlade)
2. Click **New registration** (top left)
3. Fill in the details:
   - **Name**: Outlook Calendar Integration (or any name)
   - **Supported account types**: "Accounts in any organizational directory (Any Azure AD directory - Multitenant)"
   - **Redirect URI**: Select "Web" and enter: `https://login.microsoftonline.com/common/oauth2/nativeclient`
4. Click **Register**

### Step 3: Get Your Credentials

After registration, you'll see the app overview. Copy these two values:

1. **Application (client) ID** - Copy this
2. **Directory (tenant) ID** - Copy this

**No client secret needed!** This version uses your login instead.

### Step 4: Grant API Permissions (User Consent)

1. In your app registration, go to **API permissions** in the left menu
2. Click **Add a permission** > **Microsoft Graph**
3. Select **Delegated permissions** (NOT Application permissions)
4. Search for and select:
   - **Calendars.ReadWrite**
5. Click **Add permissions**
6. **Do NOT click "Grant admin consent"** - this is not needed!
7. The script will prompt you to consent when you first run it

### Step 5: Configure the Script

Open `outlook_calendar_user_auth.py` and update the configuration section at the top:

```python
CLIENT_ID = "your-client-id-here"
TENANT_ID = "your-tenant-id-here"
```

That's it! No client secret needed.

## Usage

### First Run (Authentication)

When you run the script for the first time:

```bash
python scripts/outlook_calendar_user_auth.py
```

1. A browser window will open automatically
2. Login with your **company email and password**
3. You'll see a permission request: "Outlook Calendar Integration wants to access your calendar"
4. Click **Accept** to grant permission
5. The script will authenticate and continue

Subsequent runs will use cached credentials (no login needed unless token expires).

### Interactive Mode

After authentication, you'll see a menu:
1. Create calendar event
2. List upcoming events
3. Exit

### Creating an Event

Select option 1 and provide:
- Event subject
- Start time (YYYY-MM-DD HH:MM)
- End time (YYYY-MM-DD HH:MM)
- Description (optional)
- Location (optional)
- Attendees (comma-separated emails, optional)
- Whether to create as Teams meeting (y/n)

### Listing Events

Select option 2 to see your upcoming calendar events.

## Programmatic Usage

You can also use the functions in your own code:

```python
from outlook_calendar_user_auth import get_access_token_user_flow, create_calendar_event, format_datetime_for_api
from datetime import datetime, timedelta

# Get access token (prompts for login on first call)
access_token = get_access_token_user_flow()

# Create an event
result = create_calendar_event(
    access_token=access_token,
    subject="Team Meeting",
    start_datetime=format_datetime_for_api(datetime.now() + timedelta(days=1, hours=10)),
    end_datetime=format_datetime_for_api(datetime.now() + timedelta(days=1, hours=11)),
    body="Weekly team sync",
    location="Conference Room A",
    attendees=["user1@example.com", "user2@example.com"],
    is_online_meeting=True
)

print(f"Event created with ID: {result['id']}")
```

## Available Functions

### `get_access_token_user_flow()`
Authenticates with Microsoft Graph API using your credentials. Opens a browser window for login on first call. Uses cached token on subsequent calls.

### `create_calendar_event(access_token, subject, start_datetime, end_datetime, ...)`
Creates a calendar event in YOUR calendar.

**Parameters:**
- `access_token` (str): Microsoft Graph API access token
- `subject` (str): Event title
- `start_datetime` (str): Start time in ISO format (e.g., "2026-11-04T10:00:00")
- `end_datetime` (str): End time in ISO format
- `body` (str, optional): Event description
- `location` (str, optional): Physical location
- `attendees` (list, optional): List of email addresses
- `is_online_meeting` (bool, optional): Create as Teams meeting

**Returns:** API response as dictionary

### `list_calendar_events(access_token, limit=10)`
Lists upcoming calendar events from YOUR calendar.

**Parameters:**
- `access_token` (str): Microsoft Graph API access token
- `limit` (int): Maximum number of events to return

**Returns:** API response as dictionary

## Troubleshooting

### "Authentication failed: AADSTS50011"
- Your CLIENT_ID or TENANT_ID is incorrect
- Double-check you copied the right values from Azure Portal

### "Authentication failed: consent_required"
- You need to grant permission when prompted in the browser
- Make sure you clicked "Accept" on the consent screen

### "Failed to create event: 403"
- You may not have permission to create events in your calendar
- Check that Calendars.ReadWrite permission is granted
- Try removing and re-adding the API permission

### "Failed to create event: 401"
- Your access token may have expired
- Run the script again - it will prompt for re-authentication

### Browser doesn't open
- If running on a headless server, you'll need to use the device code flow
- Contact your IT for alternative authentication methods

### Company blocks the redirect URI
- If your company blocks `https://login.microsoftonline.com/common/oauth2/nativeclient`
- You may need to use a different redirect URI or get IT approval
- Ask your IT team if they can allow this redirect URI

## Security Notes

- **This script authenticates as YOU** - it acts on your behalf
- Tokens are cached locally (securely) but can be cleared if needed
- No client secret is stored (uses your login instead)
- The app only has access to YOUR calendar (not others')
- You can revoke access anytime in Azure Portal under your app registrations

## Important Limitations

### What This CAN Do:
- ✅ Create events in YOUR calendar
- ✅ List events from YOUR calendar
- ✅ Invite others to events
- ✅ Create Teams meetings
- ✅ Run from your laptop with your credentials

### What This CANNOT Do:
- ❌ Access other users' calendars
- ❌ Run as a background service without user interaction
- ❌ Access shared calendars you don't have permission for
- ❌ Automate without your authentication token (expires periodically)

## When to Use Which Version?

| Use Case | Use This Version (User Auth) | Use Admin Version |
|----------|------------------------------|-------------------|
| Personal automation scripts | ✅ Yes | ❌ Overkill |
| Running from your laptop | ✅ Yes | ❌ No admin access |
| Background/scheduled jobs | ❌ Needs user login | ✅ Yes |
| Accessing shared calendars | ❌ Limited | ✅ Yes |
| Service account integration | ❌ No | ✅ Yes |
| Quick setup, no IT involved | ✅ Yes | ❌ Needs admin |

## Advanced: Device Code Flow (for headless environments)

If you need to run this on a server without a browser, you can use the device code flow. Modify the authentication function:

```python
def get_access_token_device_code() -> str:
    app = msal.PublicClientApplication(client_id=CLIENT_ID, authority=AUTHORITY)
    
    flow = app.initiate_device_flow(scopes=SCOPE)
    print(flow["message"])  # Shows a code and URL
    print("Go to the URL, enter the code, and authenticate")
    
    result = app.acquire_token_by_device_flow(flow=flow)
    if "access_token" in result:
        return result["access_token"]
    else:
        raise Exception(f"Authentication failed: {result}")
```

## Support

For issues with:
- **App registration**: Any user can do this - no IT needed
- **Permission consent**: You grant it yourself during first run
- **Script errors**: Review the error message and check configuration
- **Company policies**: Contact your IT if Azure Portal is blocked

## Comparison with MS Copilot Connectors

| Feature | This Script | MS Copilot Connectors |
|---------|-------------|----------------------|
| Setup time | 5 minutes | Depends on IT |
| Admin access needed | NO | YES |
| Your control | Full control | Limited by connector |
| Customizable | Yes | Limited |
| Works offline | Yes (cached token) | No |
| Cost | Free | May require license |

## License

This script is provided as-is for integration with your support framework.
