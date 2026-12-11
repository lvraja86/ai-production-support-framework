# Decision: Microsoft 365 Calendar API Integration

## Decision ID
MEM-DEC-003

## Date
2026-11-04

## Decision
Create Python scripts for Microsoft 365/Outlook calendar API integration to enable calendar event creation and management without relying on MS Copilot connectors. Provide two authentication methods: (1) Admin/service account for background jobs, and (2) User authentication for personal automation without admin access.

## Context
- User's office laptop has MS Copilot but connectors/tool calling are not enabled
- User needs to create calendar events programmatically
- User does NOT have Azure AD administrator access
- Microsoft Graph API provides direct access to Outlook calendar
- Azure AD app registration required for authentication
- Need both interactive and programmatic usage modes
- Need solution that works with employee credentials (user consent) instead of requiring admin approval

## Alternatives Considered
1. **Use MS Copilot connectors**: Not available/enabled on office laptop
2. **Use Microsoft Power Automate**: Requires additional setup and licensing
3. **Use third-party calendar APIs**: Less integration with existing Office 365 environment
4. **Direct Graph API with admin access**: Not possible - user lacks admin privileges
5. **Direct Graph API with user authentication**: Selected - any user can register app and grant consent

## Decision Rationale
- **No admin access required**: User can register app and grant consent themselves
- **Two versions provided**:
  - Admin version: For organizations with admin access (service account, background jobs)
  - User version: For personal automation without admin involvement
- **User authentication flow**: Uses delegated permissions with user consent
- **Interactive browser login**: First run prompts user to login and grant permission
- **Token caching**: Subsequent runs use cached credentials (no repeated login)
- **Well-documented**: Comprehensive READMEs with comparison tables
- **Framework compatible**: Fits into scripts/ directory structure

## Implementation

### Version 1: Admin/Service Account (outlook_calendar.py)
- Authentication using MSAL client credentials flow
- Requires Azure AD admin to register app and grant admin consent
- Uses Application permissions
- Suitable for background jobs and service automation
- Created comprehensive setup guide

### Version 2: User Authentication (outlook_calendar_user_auth.py)
- Authentication using MSAL public client flow
- Any user can register app in Azure AD
- Uses Delegated permissions with user consent
- Browser-based login on first run
- Token caching for subsequent runs
- Acts on behalf of the authenticated user
- No client secret needed
- Created comprehensive setup guide with troubleshooting

### Version 3: Outlook Desktop Automation (outlook_desktop.py)
- Uses COM automation to control Outlook desktop application
- No Azure AD or app registration required
- Uses pywin32 for Windows COM integration
- Requires Outlook installed on the computer
- Suitable when organization blocks Azure AD app registration
- Works offline (after Outlook syncs)
- Created comprehensive setup guide

### Documentation
- Created separate READMEs for each version
- Added comparison table showing when to use each version
- Included security considerations for all approaches
- Documented limitations of each approach

## Usage

### Outlook Desktop Version (Recommended When Azure AD Blocked)
```bash
python scripts/outlook_desktop.py
```
- Requires Outlook installed on your computer
- No Azure AD or app registration needed
- Uses COM automation to control Outlook
- Works immediately - just install pywin32

### User Authentication Version (If You Can Register Apps)
```bash
python scripts/outlook_calendar_user_auth.py
```
- First run: Browser opens, login with employee credentials, grant permission
- Subsequent runs: Uses cached token
- Acts as YOU (your calendar)

### Admin Version (If You Get Admin Access Later)
```bash
python scripts/outlook_calendar.py
```
- Requires admin to register app and grant consent
- Acts as service account
- Suitable for background jobs

## Prerequisites

### Desktop Version
- Microsoft Outlook installed on Windows
- Outlook configured with your email account
- Python 3.7+
- Package: pywin32

### User Version
- Ability to access Azure Portal (most users can)
- Company email/credentials
- Python 3.7+
- Packages: msal, requests
- Azure AD app with Delegated permissions (you register it)

### Admin Version
- Azure AD administrator access
- Python 3.7+
- Packages: msal, requests
- Azure AD app with Application permissions (admin grants consent)

## Security Considerations

### User Version
- No client secret stored (uses your login)
- Tokens cached locally but can be cleared
- App only has access to YOUR calendar
- You can revoke access anytime in Azure Portal
- No admin consent required

### Admin Version
- Client secret should be stored securely (environment variables recommended)
- Never commit secrets to version control
- Service account has broader access
- Requires admin oversight

## Impact
- Enables calendar event creation without MS Copilot connectors
- Provides solution for users without admin access
- Two versions accommodate different organizational scenarios
- User version: Quick setup, no IT involvement needed
- Admin version: Suitable for enterprise automation
- Maintains security through Azure AD authentication

## Important Limitations

### Desktop Version
- Requires Outlook installed on Windows
- Only works on Windows (COM automation)
- Outlook must be running or script launches it
- Cannot access other users' calendars
- Events sync when Outlook connects to Exchange

### User Version
- Can only access YOUR calendar (not others')
- Cannot run as background service without user interaction
- Tokens expire periodically (need to re-authenticate)
- Limited to delegated permissions scope
- Browser required for initial authentication
- Organization may block app registration

## Future Enhancements
- Add event update and delete operations
- Add recurring event support
- Add calendar view/listing by date range
- Integrate with framework workflows (e.g., schedule incident reviews)
- Add support for device code flow (headless environments)
- Add support for shared calendars (with proper permissions)

## Related Artifacts
- scripts/outlook_calendar.py (admin version)
- scripts/outlook_calendar_README.md (admin documentation)
- scripts/outlook_calendar_user_auth.py (user version)
- scripts/outlook_calendar_user_auth_README.md (user documentation)
- scripts/outlook_desktop.py (desktop COM automation version)
- scripts/outlook_desktop_README.md (desktop documentation)
- scripts/requirements-calendar.txt
- provenance/PROVENANCE-LEDGER.md

## Review Date
2026-12-04 (1 month review)
