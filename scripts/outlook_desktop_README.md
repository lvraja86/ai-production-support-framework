# Outlook Desktop Automation

Create calendar events using your installed Microsoft Outlook desktop application - **no Azure AD, no app registration, no admin access required!**

## Why This Approach?

When your organization blocks Azure AD app registration, you can still automate Outlook by using the desktop application directly through COM automation.

## Prerequisites

1. **Microsoft Outlook installed** on your computer
2. **Outlook configured** with your email account
3. **Python 3.7+**
4. Install required package:
   ```bash
   pip install pywin32
   ```

## Installation

```bash
pip install pywin32
```

## Usage

### Interactive Mode

```bash
python scripts/outlook_desktop.py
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
- Reminder time (default 15 minutes before)

The event will be created in your Outlook calendar and an Outlook window will open showing the event details.

### Listing Events

Select option 2 to see your upcoming calendar events.

## Programmatic Usage

```python
from outlook_desktop import create_outlook_event
from datetime import datetime, timedelta

success = create_outlook_event(
    subject="Team Meeting",
    start_datetime=datetime.now() + timedelta(days=1, hours=10),
    end_datetime=datetime.now() + timedelta(days=1, hours=11),
    body="Weekly team sync",
    location="Conference Room A",
    attendees=["user1@example.com", "user2@example.com"],
    reminder_minutes=15
)

if success:
    print("Event created!")
```

## Available Functions

### `create_outlook_event(subject, start_datetime, end_datetime, ...)`
Creates a calendar event in Outlook.

**Parameters:**
- `subject` (str): Event title
- `start_datetime` (datetime): Start time
- `end_datetime` (datetime): End time
- `body` (str, optional): Event description
- `location` (str, optional): Physical location
- `attendees` (list, optional): List of email addresses
- `reminder_minutes` (int, optional): Reminder time in minutes (default: 15)

**Returns:** True if successful, False otherwise

### `list_upcoming_events(days=7)`
Lists upcoming calendar events.

**Parameters:**
- `days` (int): Number of days to look ahead (default: 7)

**Returns:** List of appointment objects

## Troubleshooting

### "Could not connect to Outlook"
- Make sure Outlook is installed
- Try opening Outlook first before running the script
- Check that your email account is configured in Outlook

### "No module named 'win32com'"
- Install the required package: `pip install pywin32`

### Event not showing in calendar
- Check that Outlook is synced with your Exchange server
- Look in the Outlook window that opens - the event should be visible there
- Try manually creating an event in Outlook to verify your calendar is working

### Attendees not added
- Ensure email addresses are valid
- Check that recipients are resolved (Outlook will validate them)

## Comparison with Other Methods

| Method | Azure AD Required | Outlook Required | Internet Required | Use Case |
|--------|------------------|------------------|-------------------|----------|
| **Outlook Desktop** | ❌ No | ✅ Yes | ❌ No | Personal automation on your computer |
| **Graph API (User Auth)** | ✅ Yes | ❌ No | ✅ Yes | When you can register apps |
| **Graph API (Admin Auth)** | ✅ Yes | ❌ No | ✅ Yes | Enterprise automation |
| **MS Copilot Connectors** | ✅ Yes | ❌ No | ✅ Yes | When connectors are enabled |

## Advantages

- ✅ **No Azure AD access needed**
- ✅ **No app registration required**
- ✅ **No admin permissions needed**
- ✅ **Works offline** (after Outlook syncs)
- ✅ **Direct integration** with your Outlook
- ✅ **Simple setup** - just install pywin32

## Limitations

- ❌ Requires Outlook installed on your computer
- ❌ Only works on Windows (COM automation)
- ❌ Outlook must be running or script launches it
- ❌ Cannot access other users' calendars
- ❌ Events sync when Outlook connects to Exchange

## Security Considerations

- Script runs with your user permissions
- Events are created with your Outlook account
- No external API calls or authentication tokens
- All operations happen locally on your computer

## Advanced Usage

### Creating Recurring Events
```python
# The basic script doesn't support recurring events yet
# You can modify the appointment object to add recurrence:
appointment.RecurrencePattern = "FREQ=WEEKLY;BYDAY=MO,WE,FR"
```

### Adding Categories
```python
appointment.Categories = "Work;Important"
```

### Setting Importance
```python
appointment.Importance = 2  # 0=Low, 1=Normal, 2=High
```

## When to Use This

✅ Your organization blocks Azure AD app registration  
✅ You have Outlook installed on your computer  
✅ You need personal automation (not enterprise-wide)  
✅ You want a simple solution without complex setup  

## When NOT to Use This

❌ You need to run on Linux/Mac (no Outlook)  
❌ You need enterprise-wide automation  
❌ You need to access shared calendars  
❌ You need to run on a server without Outlook  

## Alternative: Browser-Based URL

If you can't use Outlook desktop either, you can create events via browser URL:

```python
import webbrowser
from datetime import datetime

def create_event_via_browser(subject, start, end, location=""):
    """Create event by opening Outlook web in browser."""
    # Format dates for URL
    start_str = start.strftime("%Y-%m-%dT%H:%M:%S")
    end_str = end.strftime("%Y-%m-%dT%H:%M:%S")
    
    url = f"https://outlook.office.com/calendar/action/compose?subject={subject}&startdt={start_str}&enddt={end_str}&location={location}"
    webbrowser.open(url)
```

This opens Outlook Web App with pre-filled event details.

## Support

For issues with:
- **Outlook installation**: Contact your IT department
- **pywin32 installation**: Check Python and pip are working
- **Script errors**: Review the error message and check Outlook is running

## License

This script is provided as-is for integration with your support framework.
