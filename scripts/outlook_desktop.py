"""
Outlook Desktop Automation
Create calendar events using Microsoft Outlook desktop application
No Azure AD or app registration required!

Prerequisites:
1. Microsoft Outlook installed on your computer
2. Outlook must be configured with your email account
3. Install required package: pip install pywin32

Usage:
1. Run: python outlook_desktop.py
2. Follow the interactive prompts
3. Events will be created in your Outlook calendar
"""

import win32com.client
from datetime import datetime, timedelta
from typing import Optional, List

# ============================================
# OUTLOOK AUTOMATION FUNCTIONS
# ============================================
def create_outlook_event(
    subject: str,
    start_datetime: datetime,
    end_datetime: datetime,
    body: Optional[str] = None,
    location: Optional[str] = None,
    attendees: Optional[List[str]] = None,
    reminder_minutes: int = 15
) -> bool:
    """
    Create a calendar event in Outlook desktop application.
    
    Args:
        subject: Event title
        start_datetime: Start time as datetime object
        end_datetime: End time as datetime object
        body: Event description (optional)
        location: Physical location (optional)
        attendees: List of email addresses (optional)
        reminder_minutes: Reminder time in minutes before event (default: 15)
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Connect to Outlook
        outlook = win32com.client.Dispatch("Outlook.Application")
        
        # Create a new appointment
        appointment = outlook.CreateItem(1)  # 1 = olAppointmentItem
        
        # Set appointment properties
        appointment.Subject = subject
        appointment.Start = start_datetime
        appointment.End = end_datetime
        appointment.ReminderSet = True
        appointment.ReminderMinutesBeforeStart = reminder_minutes
        
        if body:
            appointment.Body = body
        
        if location:
            appointment.Location = location
        
        if attendees:
            for attendee in attendees:
                appointment.Recipients.Add(attendee)
        
        # Required attendees
        if attendees:
            appointment.Recipients.ResolveAll()
        
        # Save and display the appointment
        appointment.Save()
        appointment.Display(True)  # True = display in modal window
        
        return True
        
    except Exception as e:
        print(f"Error creating Outlook event: {e}")
        return False

def list_upcoming_events(days: int = 7) -> List:
    """
    List upcoming events from Outlook calendar.
    
    Args:
        days: Number of days to look ahead (default: 7)
    
    Returns:
        List of appointment objects
    """
    try:
        outlook = win32com.client.Dispatch("Outlook.Application")
        namespace = outlook.GetNamespace("MAPI")
        
        # Get the default calendar folder
        calendar = namespace.GetDefaultFolder(9)  # 9 = olFolderCalendar
        
        # Get items in the date range
        start_date = datetime.now()
        end_date = start_date + timedelta(days=days)
        
        items = calendar.Items
        items.Sort("[Start]")
        items.IncludeRecurrences = True
        
        # Filter by date range
        filter_str = f"[Start] >= '{start_date.strftime('%m/%d/%Y %H:%M')}' AND [End] <= '{end_date.strftime('%m/%d/%Y %H:%M')}'"
        items = items.Restrict(filter_str)
        
        return list(items)
        
    except Exception as e:
        print(f"Error listing Outlook events: {e}")
        return []

# ============================================
# UTILITY FUNCTIONS
# ============================================
def parse_datetime_input(prompt: str) -> datetime:
    """Parse datetime input from user."""
    while True:
        try:
            date_str = input(f"{prompt} (YYYY-MM-DD HH:MM): ")
            return datetime.strptime(date_str, "%Y-%m-%d %H:%M")
        except ValueError:
            print("Invalid format. Please use YYYY-MM-DD HH:MM (e.g., 2026-11-04 10:00)")

def parse_reminder_input() -> int:
    """Parse reminder time input from user."""
    while True:
        try:
            minutes = input("Reminder minutes before event (default 15): ")
            if not minutes:
                return 15
            return int(minutes)
        except ValueError:
            print("Please enter a valid number.")

# ============================================
# INTERACTIVE MODE
# ============================================
def interactive_create_event():
    """Interactive mode to create a calendar event."""
    print("\n=== Create Outlook Calendar Event ===\n")
    
    try:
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
        
        reminder_minutes = parse_reminder_input()
        
        # Create event
        print("\nCreating event in Outlook...")
        success = create_outlook_event(
            subject=subject,
            start_datetime=start_dt,
            end_datetime=end_dt,
            body=body,
            location=location,
            attendees=attendees,
            reminder_minutes=reminder_minutes
        )
        
        if success:
            print("\n✓ Event created successfully!")
            print("  The event should be visible in your Outlook calendar.")
            print("  An Outlook window should have opened with the event details.")
        else:
            print("\n✗ Failed to create event.")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")

def interactive_list_events():
    """Interactive mode to list calendar events."""
    print("\n=== List Upcoming Events ===\n")
    
    try:
        days = input("How many days ahead to look? (default 7): ")
        days = int(days) if days else 7
        
        events = list_upcoming_events(days=days)
        
        if not events:
            print(f"No events found in the next {days} days.")
            return
        
        print(f"\nFound {len(events)} upcoming events:\n")
        for event in events:
            print(f"  Subject: {event.Subject}")
            print(f"  Start: {event.Start}")
            print(f"  End: {event.End}")
            if event.Location:
                print(f"  Location: {event.Location}")
            print()
        
    except Exception as e:
        print(f"\n✗ Error: {e}")

# ============================================
# PROGRAMMATIC USAGE EXAMPLE
# ============================================
def example_programmatic_usage():
    """
    Example of programmatic usage without interactive prompts.
    """
    # try:
    #     success = create_outlook_event(
    #         subject="Team Standup",
    #         start_datetime=datetime.now() + timedelta(days=1, hours=10),
    #         end_datetime=datetime.now() + timedelta(days=1, hours=10, minutes=30),
    #         body="Daily team standup meeting",
    #         location="Conference Room A",
    #         attendees=["user1@example.com", "user2@example.com"],
    #         reminder_minutes=15
    #     )
    #     if success:
    #         print("Event created successfully!")
    # except Exception as e:
    #     print(f"Error: {e}")
    pass

# ============================================
# MAIN
# ============================================
if __name__ == "__main__":
    print("Outlook Desktop Automation")
    print("=" * 40)
    print("\nThis script uses your installed Outlook desktop application.")
    print("No Azure AD or app registration required!\n")
    
    # Check if Outlook is installed
    try:
        import win32com.client
        outlook = win32com.client.Dispatch("Outlook.Application")
        print("✓ Outlook detected and accessible.\n")
    except Exception as e:
        print("✗ Error: Could not connect to Outlook.")
        print("  Make sure Outlook is installed and running.")
        print(f"  Error details: {e}")
        exit(1)
    
    # Main menu
    while True:
        print("Select an option:")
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
