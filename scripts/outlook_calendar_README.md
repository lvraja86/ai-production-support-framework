# Microsoft 365 Calendar API Integration

Simple Python script to create and manage calendar events using Microsoft Graph API.

## Prerequisites

1. **Python 3.7+** installed
2. **Azure AD Administrator access** (to register the app)

## Setup Instructions

### Step 1: Install Required Packages

```bash
pip install msal requests
```

Or use the requirements file:
```bash
pip install -r requirements.txt
```

### Step 2: Register an App in Azure AD

1. Go to [Azure Portal](https://portal.azure.com/)
2. Navigate to **Azure Active Directory** > **App registrations**
3. Click **New registration**
4. Fill in the details:
   - **Name**: Outlook Calendar Integration (or any name you prefer)
   - **Supported account types**: "Accounts in any organizational directory (Any Azure AD directory - Multitenant)"
   - **Redirect URI**: Web > `https://login.microsoftonline.com/common/oauth2/nativeclient`
5. Click **Register**

### Step 3: Get Your Credentials

After registration, you'll see the app overview. Note down:

1. **Application (client) ID** - Copy this
2. **Directory (tenant) ID** - Copy this
3. **Client Secret**:
   - Go to **Certificates & secrets** in the left menu
   - Click **New client secret**
   - Add a description (e.g., "Calendar API access")
   - Choose an expiration period
   - Click **Add**
   - **Copy the secret value immediately** (you won't see it again!)

### Step 4: Grant API Permissions

1. In your app registration, go to **API permissions** in the left menu
2. Click **Add a permission** > **Microsoft Graph**
3. Select **Delegated permissions** (or **Application permissions** for service-to-service)
4. Search for and select:
   - **Calendars.ReadWrite**
5. Click **Add permissions**
6. Click **Grant admin consent for [your organization]** button
7. Click **Yes** to confirm

### Step 5: Configure the Script

Open `outlook_calendar.py` and update the configuration section at the top:

```python
CLIENT_ID = "your-client-id-here"
CLIENT_SECRET = "your-client-secret-here"
TENANT_ID = "your-tenant-id-here"
```

## Usage

### Interactive Mode

Run the script and follow the prompts:

```bash
python outlook_calendar.py
```

You'll see a menu:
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
from outlook_calendar import get_access_token, create_calendar_event, format_datetime_for_api
from datetime import datetime, timedelta

# Get access token
access_token = get_access_token()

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

### `get_access_token()`
Authenticates with Microsoft Graph API and returns an access token.

### `create_calendar_event(access_token, subject, start_datetime, end_datetime, ...)`
Creates a calendar event.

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
Lists upcoming calendar events.

**Parameters:**
- `access_token` (str): Microsoft Graph API access token
- `limit` (int): Maximum number of events to return

**Returns:** API response as dictionary

## Troubleshooting

### "Could not acquire token"
- Verify your CLIENT_ID, CLIENT_SECRET, and TENANT_ID are correct
- Check that the client secret hasn't expired
- Ensure API permissions are granted with admin consent

### "Failed to create event: 403"
- Check that Calendars.ReadWrite permission is granted
- Verify admin consent was granted for the permissions

### "Failed to create event: 401"
- Your access token may have expired
- Try running the script again to get a fresh token

### Time Zone Issues
The script uses UTC by default. If you need local time, modify the `timeZone` parameter in the event data:
```python
"timeZone": "Eastern Standard Time"  # or your local timezone
```

## Security Notes

- **Never commit** your CLIENT_SECRET to version control
- Store secrets in environment variables or a separate config file
- Use Application permissions (service-to-service) for background jobs
- Use Delegated permissions for user-initiated actions
- Consider using Azure Key Vault for production deployments

## Advanced Configuration

### Using Environment Variables

For better security, use environment variables instead of hardcoding credentials:

```python
import os

CLIENT_ID = os.getenv("AZURE_CLIENT_ID")
CLIENT_SECRET = os.getenv("AZURE_CLIENT_SECRET")
TENANT_ID = os.getenv("AZURE_TENANT_ID")
```

Then set them in your shell:
```bash
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"
```

### Different Authentication Flows

The script uses the **Client Credentials Flow** (service-to-service). For user-interactive scenarios, you can use the **Authorization Code Flow**. See the [MSAL documentation](https://msal-python.readthedocs.io/) for details.

## Support

For issues with:
- **Azure AD registration**: Contact your IT administrator
- **API permissions**: Check Microsoft Graph documentation
- **Script errors**: Review the error message and check configuration

## License

This script is provided as-is for integration with your support framework.
