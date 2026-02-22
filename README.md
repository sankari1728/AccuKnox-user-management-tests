# OrangeHRM User Management Test Automation

Comprehensive automated test suite for OrangeHRM user management using Playwright and Python. This script demonstrates the complete CRUD lifecycle: Create, Read (Search), Update (Edit), and Delete operations on user records.

## 📋 Project Overview

This test automation script performs the following operations on OrangeHRM (Open Source HR Management System):

1. **Login** - Authenticates to the OrangeHRM system
2. **Create Employee** - Adds a new employee with auto-incremented counter
3. **Create System User** - Creates an admin system user linked to the employee
4. **Search User** - Searches for the newly created user by employee name
5. **Edit User** - Opens the edit form and updates the username with "edited" prefix
6. **Save Changes** - Persists the updated user details
7. **Display in Admin Module** - Navigates to admin and searches for the edited user
8. **Wait & Display Results** - Shows results in HTML table format for 8 seconds
9. **Delete User** - Clicks delete icon and confirms deletion via alert dialog
10. **Verify Deletion** - Searches again to confirm "No record found"

## 🔧 Prerequisites

- **Python** 3.8 or higher
- **pip** (Python package manager)
- Internet connection (for accessing the OrangeHRM demo site)

## 📦 Installation & Setup

### 1. Clone or Download the Repository

```bash
git clone https://github.com/yourusername/orangehrm-test-automation.git
cd orangehrm-test-automation
```

### 2. Create a Virtual Environment (Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install Playwright directly:

```bash
pip install playwright==1.40.0
python -m playwright install chromium
```

## 🚀 Running the Test Cases

### Run the Complete Test Suite

```bash
python Test_Assignment.py
```

### Expected Output

The script will:
- Clear browser cache and cookies
- Log in to OrangeHRM demo site
- Create a new employee record
- Create a system user (Admin role)
- Search for the newly created user
- Open the user edit form
- Update the username
- Save the changes
- Display success messages

Expected final output:
```
[OK] User creation completed for username: TstSky57
[OK] Successfully Updated×
[OK] User details updated successfully!
[OK] Username changed from 'TstSky57' to 'editedTstSky57'
```

## 📝 Demo Credentials

```
URL: https://opensource-demo.orangehrmlive.com
Username: Admin
Password: admin123
```

## 📊 Playwright Version Used

- **Playwright**: 1.40.0
- **sync_api**: Synchronous API
- **Browser**: Chromium (headless: false - visible browser window)

## 📂 Project Structure

```
orangehrm-test-automation/
├── Test_Assignment.py          # Main test script
├── README.md                   # Project documentation
├── requirements.txt            # Python dependencies
├── employee_counter.txt        # Counter for employee auto-increment
├── username_counter.txt        # Counter for username auto-increment
└── venv/                       # Virtual environment directory
```

## 🔍 Test Workflow Breakdown

### Step 1: Login
- Navigates to OrangeHRM login page
- Waits for form to fully render
- Fills username and password fields
- Submits and waits for dashboard

### Step 2: Create Employee
- Navigates to Employee List
- Clicks Add Employee button
- Fills in employee details (First Name, Last Name)
- Saves the employee record
- Auto-increments employee counter

### Step 3: Create System User
- Navigates to System Users page
- Clicks Add User button
- Fills in User Role (Admin)
- Selects Employee from autocomplete
- Sets Status (Enabled)
- Enters Username (with auto-increment)
- Enters Password (both fields)
- Saves the user record

### Step 4: Search User
- Navigates back to System Users page
- Fills Employee Name search field
- Selects from dropdown
- Clicks Search button
- Verifies "1 record found"

### Step 5: Edit User
- Locates the search result row
- Clicks the edit icon (pencil icon)
- Navigates to Edit User page

### Step 6: Update Username
- Finds the username field
- Updates username with "edited" prefix
- Saves the changes
- Verifies success message

### Step 7-8: Display Edited User in Admin Module
- Navigates to Admin System Users page
- Searches for the edited user by employee name
- Displays search results in formatted HTML table
- Shows verification messages for username and employee name
- Waits for 8 seconds to allow visual verification

### Step 9-10: Delete User
- Locates the edited user row in search results
- Clicks the delete icon (first action button)
- Handles JavaScript confirmation alert
- Clicks "Yes" to confirm deletion
- Waits for deletion to complete

### Step 11: Verify Deletion
- Performs another search with same employee name
- Displays deletion verification results
- Confirms "No record found" message
- Shows success: "✓ ✓ ✓ DELETION SUCCESSFUL ✓ ✓ ✓"

## 🎯 Key Features

- ✅ Automatic counter management (employee/username)
- ✅ Dynamic form field detection
- ✅ Robust wait strategies (network idle, element visibility)
- ✅ Error handling and fallback selectors
- ✅ Success/failure message verification
- ✅ Detailed console logging
- ✅ Cross-browser compatibility (uses Chromium)

## 🐛 Debugging Tips

1. **Enable Headed Mode**: Set `headless=False` to see the browser (already enabled)
2. **Add Screenshots**: Use `page.screenshot(path="screenshot.png")`
3. **Check Console Logs**: Script prints detailed debug information
4. **Network Issues**: Ensure stable internet connection to OrangeHRM demo server
5. **Form Loading**: The script includes generous waits for Vue.js rendering

## 📌 Important Notes

- Counter files (`employee_counter.txt`, `username_counter.txt`) are created automatically
- Each run increments the counters to ensure unique data
- The demo account is publicly available and may have other users
- Browser instance runs in **headless: false** mode (visible window)
- All timestamps and data are logged in console output

## 🔐 Security Considerations

- This script uses the public OrangeHRM demo site
- Do NOT hardcode credentials in production
- Consider using environment variables for sensitive data
- Username/password fields are deliberately basic for demo purposes

## 📞 Support

For issues or questions:
1. Check the console output for detailed error messages
2. Verify internet connection to OrangeHRM demo server
3. Ensure Playwright is properly installed: `python -m playwright install`
4. Review the test workflow breakdown above

## 📄 License

This project is provided as-is for educational and testing purposes.

## ✨ Complete Test Execution Example

```bash
$ python Test_Assignment.py
Clearing cookies and cache...
Browser cache and cookies cleared

[STEP 1] Logging in to OrangeHRM...
[OK] Login successful

[STEP 2] Creating employee...
[OK] Employee created successfully

[STEP 3] Creating system user...
[OK] User creation completed for username: TstSky61
Details - Employee: TstSky User 73, Role: Admin, Status: Enabled

[STEP 4] Searching for newly created user by Employee Name...
[OK] Found user in search results!
[OK] Record count confirms: 1 record found
[OK] Search completed successfully

[STEP 5] Clicking Edit icon for the user...
[OK] Found target row containing employee TstSky User 73
[OK] Edit icon clicked

[STEP 6] Updating username in edit form...
[OK] Username updated to: editedTstSky61

[STEP 7] Saving the updated user details...
[OK] Success message: SuccessSuccessfully Updated×
[OK] User details updated successfully!
[OK] Username changed from 'TstSky61' to 'editedTstSky61'

[STEP 8] Navigating to Admin module to verify edited user...
[OK] Admin module - System Users page loaded

[STEP 8.1] Searching for edited user by employee name: TstSky User 73
[OK] Filled Employee Name field: TstSky User 73
[OK] Selected employee from dropdown

[STEP 8.2] Clicking Search button...
[OK] Search button clicked

[STEP 8.3] Displaying search results in HTML table...
================================================================================
SEARCH RESULTS - EDITED USER RECORD
================================================================================
Row 1: editedTstSky61AdminTstSky User 73Enabled
✓ VERIFIED: Edited username 'editedTstSky61' found in results!
✓ VERIFIED: Employee name 'TstSky User 73' found in results!
================================================================================
[OK] Search results displayed successfully!

[STEP 9] Waiting for 8 seconds before closing browser...
Display will remain open for 8 seconds...

[STEP 10] Deleting the edited user from the system...
[OK] Found edited user row: editedTstSky61AdminTstSky User 73Enabled
[OK] Delete icon clicked
[OK] Confirmation alert clicked - Yes
[OK] User deletion completed

[STEP 11] Verifying deletion - searching for the deleted user...
[OK] Filled Employee Name field: TstSky User 73
[OK] Search button clicked

[STEP 11.1] Displaying deletion verification results...
================================================================================
DELETION VERIFICATION - SEARCH RESULTS
================================================================================
✓ ✓ ✓ DELETION SUCCESSFUL ✓ ✓ ✓
[OK] No record found for deleted user 'editedTstSky61'
[OK] User has been successfully removed from the system
================================================================================
[OK] Deletion verification completed!

[FINAL] Closing browser now...

============================================================
TEST COMPLETED SUCCESSFULLY
============================================================
```

---

**Last Updated**: February 23, 2026
**Playwright Version**: 1.40.0
**Python**: 3.8+
