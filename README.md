# OrangeHRM User Management Test Automation

Automated test suite for OrangeHRM user management using Playwright and Python. This script creates employees, creates system users, searches for users, and edits user details.

## 📋 Project Overview

This test automation script performs the following operations on OrangeHRM (Open Source HR Management System):

1. **Login** - Authenticates to the OrangeHRM system
2. **Create Employee** - Adds a new employee with auto-incremented counter
3. **Create System User** - Creates an admin system user linked to the employee
4. **Search User** - Searches for the newly created user by employee name
5. **Edit User** - Opens the edit form and updates the username with "edited" prefix
6. **Save Changes** - Persists the updated user details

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

## ✨ Sample Test Execution

```bash
$ python Test_Assignment.py
Clearing cookies and cache...
Browser cache and cookies cleared

[STEP 1] Logging in to OrangeHRM...
[OK] Login successful

[STEP 2] Creating employee...
[OK] Employee created successfully

[STEP 3] Creating system user...
[OK] User creation completed for username: TstSky57

[STEP 4] Searching for newly created user by Employee Name...
[OK] Found user in search results!
[OK] Search completed successfully

[STEP 5] Clicking Edit icon for the user...
[OK] Edit icon clicked

[STEP 6] Updating username in edit form...
[OK] Username updated to: editedTstSky57

[STEP 7] Saving the updated user details...
[OK] User details updated successfully!
```

---

**Last Updated**: February 23, 2026
**Playwright Version**: 1.40.0
**Python**: 3.8+
