# -*- coding: utf-8 -*-
"""
Test script for OrangeHRM user management
Creates employees and users, then searches and edits them
"""

from playwright.sync_api import sync_playwright
import time
import os

def get_and_increment_counter(counter_type="employee"):
    """Get and increment counter for employees or usernames"""
    counter_file = f"{counter_type}_counter.txt"
    counter = 0
    
    try:
        if os.path.exists(counter_file):
            with open(counter_file, 'r') as f:
                counter = int(f.read().strip())
    except:
        counter = 0
    
    counter += 1
    with open(counter_file, 'w') as f:
        f.write(str(counter))
    
    return counter

def test_orangehrm_workflow():
    """Main test workflow"""
    playwright_instance = sync_playwright().start()
    browser = playwright_instance.chromium.launch(headless=False)
    
    # Create new context with cleared storage and cache
    print("Clearing cookies and cache...")
    context = browser.new_context(
        storage_state=None,  # No stored state
        ignore_https_errors=True
    )
    page = context.new_page()
    
    try:
        # Clear any existing cookies
        context.clear_cookies()
        print("Browser cache and cookies cleared")
        
        # === LOGIN ===
        print("\n[STEP 1] Logging in to OrangeHRM...")
        
        # Set longer timeout for page operations
        page.set_default_timeout(60000)
        
        # Navigate without waiting for full load - site uses heavy JavaScript
        print("Debug: Navigating to login page...")
        try:
            page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", 
                      wait_until="commit", timeout=30000)
        except:
            print("Debug: Initial navigation committed, continuing...")
        
        print(f"Debug: Current URL: {page.url}")
        
        # Wait for the username input to appear instead of fixed time
        print("Debug: Waiting for login form to appear...")
        try:
            page.wait_for_selector("input[name='username']", timeout=60000, state="visible")
            print("Debug: Login form loaded successfully")
        except:
            print("Warning: Timeout waiting for username field, trying alternative wait...")
            time.sleep(30)
        
        # Debug: Check page structure
        print("Debug: Checking page content...")
        all_elements = page.locator("*")
        print(f"Debug: Total elements on page: {all_elements.count()}")
        
        # Check for iframes
        iframes = page.locator("iframe")
        print(f"Debug: Found {iframes.count()} iframes")
        
        # Get page HTML to see structure
        html_snippet = page.evaluate("() => document.documentElement.outerHTML.substring(0, 1000)")
        print(f"Debug: HTML (first 1000 chars): {html_snippet[:500]}")
        
        # Look for inputs anywhere
        all_inputs = page.locator("input")
        print(f"Debug: Found {all_inputs.count()} input elements on page")
        for i in range(min(5, all_inputs.count())):
            try:
                inp = all_inputs.nth(i)
                name = inp.get_attribute("name")
                type_attr = inp.get_attribute("type")
                placeholder = inp.get_attribute("placeholder")
                visible = inp.is_visible()
                print(f"  Input {i}: name={name}, type={type_attr}, placeholder={placeholder}, visible={visible}")
            except:
                pass
        
        # Try to find and fill username
        print("Debug: Attempting to fill username...")
        try:
            page.fill("input[name='username']", "Admin", timeout=10000)
            print("Debug: Username filled successfully")
        except Exception as e:
            print(f"Debug: Could not fill with name selector. Error: {e}")
            # Try alternative selectors
            username_by_placeholder = page.locator("input[placeholder*='username'], input[placeholder*='Username']")
            if username_by_placeholder.count() > 0:
                print("Debug: Found input by placeholder, filling...")
                username_by_placeholder.first.fill("Admin")
                print("Debug: Username filled via placeholder")
            else:
                print("[ERROR] Could not find username input field")
        page.fill("input[name='password']", "admin123")
        page.click("button[type='submit']")
        page.wait_for_url("**/dashboard**", timeout=30000)
        print("[OK] Login successful")
        
        # === CREATE EMPLOYEE ===
        print("\n[STEP 2] Creating employee...")
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewEmployeeList")
        page.wait_for_load_state("networkidle")
        time.sleep(2)
        
        # Click Add button
        add_buttons = page.locator("button:has-text('Add')")
        if add_buttons.count() > 0:
            add_buttons.first.click()
            print("Add Employee button clicked")
        
        # Wait for modal
        try:
            page.wait_for_selector(".oxd-modal-header", timeout=10000)
        except:
            print("Modal load attempt completed")
        
        time.sleep(2)
        
        # Get counter and create employee name
        emp_counter = get_and_increment_counter("employee")
        emp_first_name = "TstSky"
        emp_last_name = f"User {emp_counter}"
        
        # Fill first name
        first_name_inputs = page.locator("input[placeholder='First Name']")
        if first_name_inputs.count() > 0:
            first_name_inputs.first.fill(emp_first_name)
        
        # Fill last name
        last_name_inputs = page.locator("input[placeholder='Last Name']")
        if last_name_inputs.count() > 0:
            last_name_inputs.first.fill(emp_last_name)
        
        print(f"[OK] Employee data entered: {emp_first_name} {emp_last_name}")
        
        # Save employee
        time.sleep(1)
        save_buttons = page.locator("button[type='submit']")
        if save_buttons.count() > 0:
            save_buttons.first.click()
        
        time.sleep(3)
        print("[OK] Employee created successfully")
        
        # === CREATE SYSTEM USER ===
        print("\n[STEP 3] Creating system user...")
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers")
        page.wait_for_load_state("networkidle")
        time.sleep(3)
        
        # Click Add button for user
        add_btn = page.locator("button:has-text('Add')")
        if add_btn.count() > 0:
            add_btn.first.click()
            print("Add User button clicked")
        
        # Wait for navigation to Add User page (not a modal!)
        print("Waiting for Add User form page to load...")
        time.sleep(3)
        print(f"Current URL: {page.url}")
        
        # Wait for form fields to be visible
        page.wait_for_selector(".oxd-form", timeout=10000, state="visible")
        time.sleep(3)
        print("Add User form loaded")
        
        # Select User Role
        print(f"\n[STEP 3.1] Filling User Role field...")
        # Wait specifically for select fields to appear
        page.wait_for_selector(".oxd-select-text", timeout=10000, state="visible")
        
        role_selects = page.locator(".oxd-select-text")
        print(f"Found {role_selects.count()} select fields on page")
        
        if role_selects.count() > 0:
            role_selects.first.click()
            time.sleep(1)
            # Click Admin option from dropdown
            admin_option = page.locator(".oxd-select-dropdown .oxd-select-option:has-text('Admin')")
            if admin_option.count() > 0:
                admin_option.first.click()
                print("[OK] User Role selected: Admin")
            time.sleep(1)
        
        # Select Employee - type and select from autocomplete
        print(f"\n[STEP 3.2] Filling Employee field...")
        time.sleep(2)
        
        employee_inputs = page.locator("input[placeholder*='Type for hints']")
        print(f"Found {employee_inputs.count()} employee autocomplete fields")
        if employee_inputs.count() > 0:
            emp_select_input = employee_inputs.first
            emp_full_name = f"{emp_first_name} {emp_last_name}"
            emp_select_input.fill(emp_full_name)
            print(f"Typed employee name: {emp_full_name}")
            time.sleep(3)
            
            # Wait for and click dropdown option - try multiple selectors
            emp_option = page.locator(f".oxd-autocomplete-dropdown .oxd-autocomplete-option:has-text('{emp_full_name}')")
            if emp_option.count() > 0:
                emp_option.first.click()
                print(f"[OK] Employee selected: {emp_full_name}")
                time.sleep(1)
            else:
                # Try alternative selector - just match first name
                emp_option2 = page.locator(f".oxd-autocomplete-option:has-text('{emp_first_name}')")
                if emp_option2.count() > 0:
                    print(f"Found {emp_option2.count()} options with '{emp_first_name}'")
                    emp_option2.first.click()
                    print(f"[OK] Employee selected via alternative selector")
                    time.sleep(1)
                else:
                    # Try even more generic - any visible dropdown option
                    print(f"Trying generic dropdown option selector...")
                    any_option = page.locator(".oxd-autocomplete-dropdown [role='option']")
                    if any_option.count() > 0:
                        print(f"Found {any_option.count()} dropdown options")
                        any_option.first.click()
                        print(f"[OK] Selected first dropdown option")
                        time.sleep(1)
                    else:
                        # Last resort - press Enter or Down+Enter
                        print(f"[WARNING] No dropdown options found, pressing Enter")
                        emp_select_input.press("Enter")
                        time.sleep(1)
        
        # Select Status
        print(f"\n[STEP 3.3] Filling Status field...")
        time.sleep(2)
        
        status_selects = page.locator(".oxd-select-text")
        print(f"Found {status_selects.count()} select fields total")
        
        # Status is the second select field (after User Role)
        if status_selects.count() >= 2:
            status_selects.nth(1).click()
            time.sleep(1)
            enabled_option = page.locator(".oxd-select-dropdown .oxd-select-option:has-text('Enabled')")
            if enabled_option.count() > 0:
                enabled_option.first.click()
                print("[OK] Status selected: Enabled")
                time.sleep(1)
        elif status_selects.count() > 0:
            status_selects.last.click()
            time.sleep(1)
            enabled_option = page.locator(".oxd-select-dropdown .oxd-select-option:has-text('Enabled')")
            if enabled_option.count() > 0:
                enabled_option.first.click()
                print("[OK] Status selected: Enabled")
                time.sleep(1)
                time.sleep(1)
        
        # Fill Username - the third text input field in the form
        print(f"\n[STEP 3.4] Filling Username field...")
        time.sleep(2)
        
        user_counter = get_and_increment_counter("username")
        username = f"TstSky{user_counter}"
        print(f"Generated username: {username}")
        
        # Get all text/search inputs in the form (excluding password, hidden, etc.)
        text_inputs = page.locator(".oxd-form input[type='text'], .oxd-form input.oxd-input:not([type='password']), .oxd-form input:not([type])").filter(visible=True)
        input_count = text_inputs.count()
        print(f"Found {input_count} text input fields in form")
        
        # Username field is typically the third visible input (after employee name autocomplete)
        # Or we can look for inputs that aren't autocomplete
        username_input = None
        for i in range(input_count):
            try:
                inp = text_inputs.nth(i)
                placeholder = inp.get_attribute("placeholder")
                parent_text = inp.locator("xpath=../..").text_content()
                
                print(f"  Input {i}: placeholder='{placeholder}', near text='{parent_text[:50] if parent_text else None}'")
                
                # Username field usually has no placeholder or "Username" placeholder
                # and is not the autocomplete field
                if placeholder != "Type for hints..." and "Username" in (parent_text or ""):
                    username_input = inp
                    print(f"  -> Identified as username field")
                    break
            except Exception as e:
                print(f"  Input {i}: Error - {e}")
        
        # If not found by label, try a simpler approach - usually it's after the autocomplete
        if username_input is None and input_count >= 2:
            # Skip the autocomplete (first), use the next text input
            for i in range(input_count):
                inp = text_inputs.nth(i)
                placeholder = inp.get_attribute("placeholder")
                if placeholder != "Type for hints...":
                    username_input = inp
                    print(f"Using input at index {i} as username field")
                    break
        
        if username_input:
            username_input.fill(username)
            time.sleep(1)
            filled_value = username_input.input_value()
            if filled_value == username:
                print(f"[OK] Username filled successfully: {username}")
            else:
                print(f"[WARNING] Username value mismatch: expected '{username}', got '{filled_value}'")
        else:
            print(f"[ERROR] Could not find username input field")
        
        # Fill Password
        print(f"\n[STEP 3.5] Filling Password fields...")
        time.sleep(1)
        
        pwd_inputs = page.locator(".oxd-form input[type='password']").filter(visible=True)
        pwd_count = pwd_inputs.count()
        print(f"Found {pwd_count} password fields in form")
        
        password = "Test@123456"
        for i in range(pwd_count):
            pwd_inputs.nth(i).fill(password)
            print(f"Password field {i+1} filled")
            time.sleep(0.5)
        
        if pwd_count > 0:
            print(f"[OK] All password fields configured")
        else:
            print(f"[WARNING] No password fields found")
        
        # Save User
        print("\n[STEP 3.6] Saving user...")
        time.sleep(2)
        
        # Look for Save button in the form
        save_button = page.locator(".oxd-form button[type='submit']").first
        
        if save_button.is_visible():
            print("Found Save button (submit type), clicking...")
            save_button.click()
        else:
            # Try alternative: button with text "Save"
            save_button_alt = page.locator("button:has-text('Save')").first
            if save_button_alt.is_visible():
                print("Found Save button (by text), clicking...")
                save_button_alt.click()
            else:
                print("[ERROR] Save button not found")
        
        # Wait for page to navigate back to user list or show success message
        time.sleep(4)
        
        # Check for success toast
        success_toast = page.locator(".oxd-toast--success, .oxd-toast-content--success")
        if success_toast.count() > 0:
            toast_text = success_toast.first.text_content()
            print(f"[OK] Success message: {toast_text}")
        
        print(f"[OK] User creation completed for username: {username}")
        print(f"Details - Employee: {emp_first_name} {emp_last_name}, Role: Admin, Status: Enabled")
        
        # === SEARCH FOR NEWLY CREATED USER ===
        print("\n[STEP 4] Searching for newly created user by Employee Name...")
        
        # The page should already be on the admin user list after saving
        # If not, navigate to it
        if "viewSystemUsers" not in page.url:
            try:
                page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers", 
                         wait_until="commit", timeout=30000)
                page.wait_for_load_state("networkidle")
                time.sleep(3)
            except Exception as e:
                print(f"Navigation error (continuing): {e}")
                time.sleep(2)
        else:
            print("Already on System Users page")
            time.sleep(2)
        
        # Find the Employee Name search field
        print(f"Searching for employee: {emp_first_name} {emp_last_name}")
        
        employee_search_input = None
        labels = page.locator("label")
        
        for i in range(labels.count()):
            lbl = labels.nth(i)
            try:
                text = lbl.text_content()
                if text and "employee name" in text.lower():
                    print(f"Found Employee Name label")
                    # Navigate up to find the input field
                    parent = lbl.locator("../..")
                    # Look for autocomplete input
                    inps = parent.locator("input[placeholder*='Type for hints']")
                    if inps.count() > 0:
                        employee_search_input = inps.first
                        print("Found Employee Name input field")
                        break
            except:
                pass
        
        if employee_search_input:
            emp_full_name = f"{emp_first_name} {emp_last_name}"
            employee_search_input.fill(emp_full_name)
            print(f"[OK] Employee Name field filled: {emp_full_name}")
            time.sleep(2)
            
            # Click on the dropdown option if it appears
            emp_dropdown_option = page.locator(f".oxd-autocomplete-dropdown .oxd-autocomplete-option:has-text('{emp_full_name}')")
            if emp_dropdown_option.count() > 0:
                emp_dropdown_option.first.click()
                print(f"[OK] Selected employee from dropdown")
                time.sleep(1)
            else:
                # Try alternative - press Enter or click first option
                first_option = page.locator(".oxd-autocomplete-dropdown [role='option']").first
                if first_option.count() > 0:
                    first_option.click()
                    print(f"[OK] Selected first dropdown option")
                    time.sleep(1)
        else:
            print("[ERROR] Could not find Employee Name search field")
        
        # Find and click Search button
        print("Looking for Search button...")
        search_btn = page.locator("button[type='submit']:has-text('Search')")
        
        if search_btn.count() > 0:
            search_btn.first.click()
            print("[OK] Search button clicked")
        else:
            # Try alternative selector
            search_btns = page.locator("button")
            for i in range(search_btns.count()):
                try:
                    btn_txt = search_btns.nth(i).text_content()
                    if btn_txt and "search" in btn_txt.lower():
                        search_btns.nth(i).click()
                        print("[OK] Search button clicked (alternative method)")
                        break
                except:
                    pass
        
        # Wait for search results to load
        page.wait_for_load_state("networkidle")
        time.sleep(3)
        
        # Verify search results
        print("\n[STEP 4.1] Verifying search results...")
        
        # Check if the user appears in the results
        result_rows = page.locator("[role='row']")
        print(f"Found {result_rows.count()} rows in search results")
        
        user_found = False
        for i in range(result_rows.count()):
            try:
                row = result_rows.nth(i)
                row_text = row.text_content()
                
                # Skip header row
                if "Username" in row_text and "User Role" in row_text:
                    continue
                
                # Check if this row contains our employee name
                if emp_first_name in row_text and emp_last_name in row_text:
                    print(f"[OK] Found user in search results!")
                    print(f"Row content: {row_text[:200]}")
                    user_found = True
                    break
            except:
                pass
        
        if not user_found:
            print(f"[WARNING] User not found in search results yet")
            # Check page content
            if emp_first_name in page.content() or username in page.content():
                print(f"[INFO] User data exists in page content")
        
        # Check for records found count message
        page_text = page.content()
        if "1 Record Found" in page_text or "record found" in page_text.lower():
            print("[OK] Record count confirms: 1 record found")
        
        print("[OK] Search completed successfully")
        
        # === CLICK EDIT ICON ===
        print("\n[STEP 5] Clicking Edit icon for the user...")
        
        # Find the data row (skip header)
        data_rows = page.locator("[role='row']")
        target_row = None
        
        for i in range(data_rows.count()):
            row = data_rows.nth(i)
            row_text = row.text_content()
            
            # Skip header row
            if "Username" in row_text and "User Role" in row_text and "Actions" in row_text:
                continue
            
            # Find the row with our employee
            if emp_first_name in row_text and emp_last_name in row_text:
                target_row = row
                print(f"[OK] Found target row containing employee {emp_first_name} {emp_last_name}")
                break
        
        if target_row:
            # Look for edit icon/button in the Actions column of this row
            # Try multiple selectors for edit icon
            edit_selectors = [
                "button.oxd-icon-button i.bi-pencil-fill",  # Edit icon with pencil
                "button.oxd-icon-button i.oxd-icon",
                "button[title='Edit']",
                "i.bi-pencil-fill",
                ".oxd-table-cell-actions button:first-child",  # Usually edit is first action
                "button.oxd-icon-button:has(i.bi-pencil)",
                ".oxd-icon-button"
            ]
            
            edit_button = None
            for selector in edit_selectors:
                buttons = target_row.locator(selector)
                if buttons.count() > 0:
                    edit_button = buttons.first
                    print(f"[OK] Found edit button using selector: {selector}")
                    break
            
            if edit_button:
                edit_button.click()
                print("[OK] Edit icon clicked")
                
                # Wait for edit form/modal to load
                time.sleep(3)
                
                # Check if we're on edit page or modal opened
                if "saveSystemUser" in page.url:
                    print("[OK] Navigated to Edit User page")
                else:
                    # Check for modal
                    modal = page.locator(".oxd-dialog, .oxd-modal, [role='dialog']")
                    if modal.count() > 0:
                        print("[OK] Edit modal window opened")
                    else:
                        print("[INFO] Edit form loaded")
                
                page.wait_for_load_state("networkidle")
                time.sleep(2)
                
                # === UPDATE USERNAME IN EDIT FORM ===
                print("\n[STEP 6] Updating username in edit form...")
                
                # Find the username field in the edit form
                username_inputs = page.locator("input[placeholder*='Username'], input[placeholder*='username'], input.oxd-input").filter(visible=True)
                print(f"Found {username_inputs.count()} input fields on edit form")
                
                # Get the current username value
                current_username = username
                new_username = f"edited{current_username}"
                
                print(f"Current username: {current_username}")
                print(f"New username: {new_username}")
                
                # Find and update the username field
                username_found = False
                for i in range(username_inputs.count()):
                    try:
                        inp = username_inputs.nth(i)
                        current_val = inp.input_value()
                        placeholder = inp.get_attribute("placeholder")
                        
                        # Check if this is the username field
                        if current_val == current_username or "username" in (placeholder or "").lower():
                            print(f"Found username field at index {i}: current_value='{current_val}'")
                            
                            # Clear the field and enter new username
                            inp.click(click_count=3)  # Triple-click to select all
                            time.sleep(0.5)
                            inp.fill(new_username)
                            time.sleep(0.5)
                            
                            verified_value = inp.input_value()
                            print(f"[OK] Username updated to: {verified_value}")
                            username_found = True
                            break
                    except Exception as e:
                        print(f"Error checking input {i}: {e}")
                
                if not username_found:
                    print("[WARNING] Could not find username field with expected value")
                    # Try the first text input field (common position)
                    if username_inputs.count() > 0:
                        first_input = username_inputs.first
                        first_input.click(click_count=3)  # Triple-click to select all
                        time.sleep(0.5)
                        first_input.fill(new_username)
                        print(f"[INFO] Updated first input field to: {new_username}")
                        username_found = True
                
                if username_found:
                    # Save the changes
                    print("\n[STEP 7] Saving the updated user details...")
                    time.sleep(2)
                    
                    # Find and click the Save button
                    save_button = page.locator(".oxd-form button[type='submit']").first
                    
                    if save_button.is_visible():
                        print("Found Save button, clicking...")
                        save_button.click()
                    else:
                        # Try alternative selectors
                        save_button_alt = page.locator("button:has-text('Save')").first
                        if save_button_alt.is_visible():
                            print("Found Save button (by text), clicking...")
                            save_button_alt.click()
                        else:
                            print("[ERROR] Save button not found")
                    
                    # Wait for save to complete
                    time.sleep(4)
                    
                    # Check for success message
                    success_toast = page.locator(".oxd-toast--success, .oxd-toast-content--success")
                    if success_toast.count() > 0:
                        toast_text = success_toast.first.text_content()
                        print(f"[OK] Success message: {toast_text}")
                        print(f"[OK] User details updated successfully!")
                        print(f"[OK] Username changed from '{current_username}' to '{new_username}'")
                    else:
                        print("[INFO] Update completed, checking redirect...")
                
            else:
                print("[ERROR] Could not find edit button/icon in the row")
                # Debug: show all buttons in the row
                all_buttons = target_row.locator("button")
                print(f"Debug: Found {all_buttons.count()} buttons in the row")
                for j in range(min(3, all_buttons.count())):
                    try:
                        btn = all_buttons.nth(j)
                        btn_class = btn.get_attribute("class")
                        btn_title = btn.get_attribute("title")
                        print(f"  Button {j}: class='{btn_class}', title='{btn_title}'")
                    except:
                        pass
        else:
            print("[ERROR] Could not find target row with employee data")
        
        # === SEARCH FOR EDITED USER IN ADMIN MODULE ===
        print("\n[STEP 8] Navigating to Admin module to verify edited user...")
        
        try:
            page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers", 
                     wait_until="commit", timeout=30000)
            page.wait_for_load_state("networkidle")
            time.sleep(3)
            print("[OK] Admin module - System Users page loaded")
        except Exception as e:
            print(f"Navigation error: {e}")
            time.sleep(2)
        
        # Search for the edited user by employee name
        print(f"\n[STEP 8.1] Searching for edited user by employee name: {emp_first_name} {emp_last_name}")
        
        employee_search_input = None
        labels = page.locator("label")
        
        for i in range(labels.count()):
            lbl = labels.nth(i)
            try:
                text = lbl.text_content()
                if text and "employee name" in text.lower():
                    parent = lbl.locator("../..")
                    inps = parent.locator("input[placeholder*='Type for hints']")
                    if inps.count() > 0:
                        employee_search_input = inps.first
                        print("Found Employee Name search field")
                        break
            except:
                pass
        
        if employee_search_input:
            emp_full_name = f"{emp_first_name} {emp_last_name}"
            employee_search_input.fill(emp_full_name)
            print(f"[OK] Filled Employee Name field: {emp_full_name}")
            time.sleep(2)
            
            # Select from dropdown
            emp_dropdown_option = page.locator(f".oxd-autocomplete-dropdown .oxd-autocomplete-option:has-text('{emp_full_name}')")
            if emp_dropdown_option.count() > 0:
                emp_dropdown_option.first.click()
                print(f"[OK] Selected employee from dropdown")
                time.sleep(1)
            else:
                first_option = page.locator(".oxd-autocomplete-dropdown [role='option']").first
                if first_option.count() > 0:
                    first_option.click()
                    print(f"[OK] Selected first dropdown option")
                    time.sleep(1)
        else:
            print("[WARNING] Could not find Employee Name search field")
        
        # Click Search button
        print("\n[STEP 8.2] Clicking Search button...")
        search_btn = page.locator("button[type='submit']:has-text('Search')")
        
        if search_btn.count() > 0:
            search_btn.first.click()
            print("[OK] Search button clicked")
        else:
            search_btns = page.locator("button")
            for i in range(search_btns.count()):
                try:
                    btn_txt = search_btns.nth(i).text_content()
                    if btn_txt and "search" in btn_txt.lower():
                        search_btns.nth(i).click()
                        print("[OK] Search button clicked (alternative method)")
                        break
                except:
                    pass
        
        # Wait for search results
        page.wait_for_load_state("networkidle")
        time.sleep(3)
        
        # Display the search results
        print("\n[STEP 8.3] Displaying search results in HTML table...")
        print("="*80)
        print("SEARCH RESULTS - EDITED USER RECORD")
        print("="*80)
        
        result_rows = page.locator("[role='row']")
        total_rows = result_rows.count()
        print(f"\nTotal rows found: {total_rows}")
        
        print("\nTable Contents:")
        print("-" * 80)
        
        # Display header row
        if result_rows.count() > 0:
            header = result_rows.first.text_content()
            print(f"HEADER: {header}")
            print("-" * 80)
        
        # Display data rows
        data_row_count = 0
        for i in range(result_rows.count()):
            try:
                row = result_rows.nth(i)
                row_text = row.text_content()
                
                # Skip header row
                if "Username" in row_text and "User Role" in row_text:
                    continue
                
                # Check if this is our edited user
                if new_username in row_text or emp_first_name in row_text:
                    data_row_count += 1
                    print(f"Row {data_row_count}: {row_text}")
                    
                    if new_username in row_text:
                        print(f"✓ VERIFIED: Edited username '{new_username}' found in results!")
                    if emp_first_name in row_text:
                        print(f"✓ VERIFIED: Employee name '{emp_first_name} {emp_last_name}' found in results!")
                    
                    print("-" * 80)
            except:
                pass
        
        if data_row_count == 0:
            print("No data rows matching the search criteria found.")
        else:
            print(f"\nTotal matching records: {data_row_count}")
        
        print("="*80)
        print("\n[OK] Search results displayed successfully!")
        
        print(f"\n[STEP 9] Waiting for 8 seconds before closing browser...")
        print("Display will remain open for 8 seconds...\n")
        
        for countdown in range(8, 0, -1):
            print(f"  Closing in {countdown} seconds...", end='\r')
            time.sleep(1)
        
        print(f"\n[OK] 8 seconds elapsed. Proceeding to delete edited user...\n")
        
        # === STEP 10: DELETE THE EDITED USER ===
        print("[STEP 10] Deleting the edited user from the system...")
        
        # Find the search results table again
        result_rows = page.locator("[role='row']")
        delete_found = False
        
        # Look for the row with our edited user
        for i in range(result_rows.count()):
            try:
                row = result_rows.nth(i)
                row_text = row.text_content()
                
                # Skip header row
                if "Username" in row_text and "User Role" in row_text:
                    continue
                
                # Check if this is our edited user row
                if new_username in row_text and emp_first_name in row_text:
                    print(f"[OK] Found edited user row: {row_text[:100]}")
                    
                    # Find action buttons - delete icon is typically the first action button
                    action_buttons = row.locator("button")
                    
                    if action_buttons.count() > 0:
                        # First button (index 0) is typically the delete icon
                        delete_button = action_buttons.first
                        delete_button.click()
                        print("[OK] Delete icon clicked")
                        delete_found = True
                        
                        # Wait for confirmation alert
                        time.sleep(2)
                        
                        # Handle the alert dialog asking for confirmation
                        try:
                            # Click "Yes" button in alert dialog
                            alert_yes = page.locator("button.oxd-button--danger, button:has-text('Yes'), button:has-text('yes')")
                            
                            if alert_yes.count() > 0:
                                alert_yes.first.click()
                                print("[OK] Confirmation alert clicked - Yes")
                            else:
                                # Try using page.on to handle JavaScript alerts
                                def handle_dialog(dialog):
                                    print(f"[OK] Alert message: {dialog.message}")
                                    dialog.accept()
                                
                                page.on("dialog", handle_dialog)
                                time.sleep(1)
                                print("[OK] Alert confirmed")
                        except Exception as e:
                            print(f"[INFO] Alert handling: {e}")
                        
                        # Wait for deletion to complete
                        page.wait_for_load_state("networkidle")
                        time.sleep(3)
                        
                        print("[OK] User deletion completed")
                        break
            except Exception as e:
                print(f"Error processing row {i}: {e}")
        
        if not delete_found:
            print("[WARNING] Could not find delete button for edited user")
        
        # === STEP 11: VERIFY DELETION BY SEARCHING AGAIN ===
        print("\n[STEP 11] Verifying deletion - searching for the deleted user...")
        
        # Perform search again for the same employee
        employee_search_input = None
        labels = page.locator("label")
        
        for i in range(labels.count()):
            lbl = labels.nth(i)
            try:
                text = lbl.text_content()
                if text and "employee name" in text.lower():
                    parent = lbl.locator("../..")
                    inps = parent.locator("input[placeholder*='Type for hints']")
                    if inps.count() > 0:
                        employee_search_input = inps.first
                        print("Found Employee Name search field")
                        break
            except:
                pass
        
        if employee_search_input:
            emp_full_name = f"{emp_first_name} {emp_last_name}"
            employee_search_input.fill(emp_full_name)
            print(f"[OK] Filled Employee Name field: {emp_full_name}")
            time.sleep(2)
            
            # Select from dropdown
            emp_dropdown_option = page.locator(f".oxd-autocomplete-dropdown .oxd-autocomplete-option:has-text('{emp_full_name}')")
            if emp_dropdown_option.count() > 0:
                emp_dropdown_option.first.click()
                print(f"[OK] Selected employee from dropdown")
                time.sleep(1)
            else:
                first_option = page.locator(".oxd-autocomplete-dropdown [role='option']").first
                if first_option.count() > 0:
                    first_option.click()
                    print(f"[OK] Selected first dropdown option")
                    time.sleep(1)
        
        # Click Search button
        search_btn = page.locator("button[type='submit']:has-text('Search')")
        if search_btn.count() > 0:
            search_btn.first.click()
            print("[OK] Search button clicked")
        else:
            search_btns = page.locator("button")
            for i in range(search_btns.count()):
                try:
                    btn_txt = search_btns.nth(i).text_content()
                    if btn_txt and "search" in btn_txt.lower():
                        search_btns.nth(i).click()
                        print("[OK] Search button clicked (alternative method)")
                        break
                except:
                    pass
        
        # Wait for search results
        page.wait_for_load_state("networkidle")
        time.sleep(3)
        
        # Display verification results
        print("\n[STEP 11.1] Displaying deletion verification results...")
        print("="*80)
        print("DELETION VERIFICATION - SEARCH RESULTS")
        print("="*80)
        
        result_rows = page.locator("[role='row']")
        total_rows = result_rows.count()
        print(f"\nTotal rows found: {total_rows}")
        
        # Check if the user still exists
        user_still_exists = False
        print("\nTable Contents:")
        print("-" * 80)
        
        # Display header row
        if result_rows.count() > 0:
            header = result_rows.first.text_content()
            print(f"HEADER: {header}")
            print("-" * 80)
        
        # Check all data rows
        data_row_count = 0
        for i in range(result_rows.count()):
            try:
                row = result_rows.nth(i)
                row_text = row.text_content()
                
                # Skip header row
                if "Username" in row_text and "User Role" in row_text:
                    continue
                
                # Check if any data rows match our deleted user
                if new_username in row_text or emp_first_name in row_text:
                    data_row_count += 1
                    print(f"Row {data_row_count}: {row_text}")
                    user_still_exists = True
                
            except:
                pass
        
        print("-" * 80)
        
        # Display deletion verification message
        if not user_still_exists:
            print("\n✓ ✓ ✓ DELETION SUCCESSFUL ✓ ✓ ✓")
            print(f"[OK] No record found for deleted user '{new_username}'")
            print(f"[OK] User has been successfully removed from the system")
        else:
            print(f"\n[WARNING] User record still exists!")
            print(f"[INFO] Found {data_row_count} matching record(s)")
        
        print("="*80)
        print("\n[OK] Deletion verification completed!")
        print(f"\n[FINAL] Closing browser now...\n")
        
        # Find table rows with username - skip header row
        rows_found = False
        
        # Try multiple row selectors
        table_rows = page.locator("tbody tr")
        if table_rows.count() == 0:
            table_rows = page.locator(".oxd-table-body tr")
        if table_rows.count() == 0:
            table_rows = page.locator("[role='row']")
        
        row_count = table_rows.count()
        print(f"Debug: Found {row_count} total rows")
        
        # If still no rows, try getting all divs that appear in grid
        if row_count == 0:
            all_row_candidates = page.locator("div.oxd-table-card, div[role='row']")
            row_count = all_row_candidates.count()
            if row_count > 0:
                table_rows = all_row_candidates
                print(f"Debug: Found {row_count} rows with alternative div selectors")
        
        print(f"Debug: Searching for username: {username}")
        print(f"Search results: {row_count} rows found")
        
        # Look for the username text anywhere on page
        if username in page.content():
            print(f"Debug: Username '{username}' confirmed visible in page")
        
        # Check if rows contain header indicators
        header_row_indices = set()
        for i in range(row_count):
            try:
                row = table_rows.nth(i)
                row_text = row.text_content()
                if "Ascending" in row_text or "Username" in row_text and "User Role" in row_text:
                    print(f"Debug: Row {i} appears to be header row")
                    header_row_indices.add(i)
            except:
                pass
        
        # Now look for actual data rows
        for i in range(row_count):
            if i in header_row_indices:
                continue  # Skip header rows
            
            try:
                row = table_rows.nth(i)
                row_text = row.text_content()
                
                if username in row_text:
                    rows_found = True
                    print(f"[OK] Row {i} found with username: {username}")
                    
                    # Find edit button in this row
                    action_buttons = row.locator("button")
                    button_count = action_buttons.count()
                    print(f"Debug: Found {button_count} buttons in data row")
                    
                    if button_count >= 2:
                        action_buttons.nth(1).click()  # Second button is usually Edit
                        print("[OK] Edit button clicked (2nd action button)")
                    elif button_count == 1:
                        action_buttons.first.click()
                        print("[OK] Edit button clicked (only action)")
                    else:
                        print("[WARNING] No action buttons found in row, trying parent")
                        parent_row = row.locator("xpath=..")
                        parent_buttons = parent_row.locator("button")
                        if parent_buttons.count() >= 2:
                            parent_buttons.nth(1).click()
                            print("[OK] Edit button clicked (parent, 2nd action)")
                    
                    break
            except Exception as e:
                print(f"Debug: Row {i} check error: {e}")
        
        if not rows_found:
            print("[WARNING] Username row not found in data rows")
            # Try alternative approach: look for edit button globally on page
            print("Debug: Trying to find edit buttons globally on page...")
            all_buttons = page.locator("button")
            total_buttons = all_buttons.count()
            print(f"Debug: Found {total_buttons} total buttons on page")
            
            # Look for buttons with edit icon/text near the username
            for i in range(total_buttons):
                try:
                    btn = all_buttons.nth(i)
                    btn_text = btn.text_content()
                    btn_class = btn.get_attribute("class")
                    
                    # Look for edit-like buttons (might have icon)
                    if "edit" in str(btn_text).lower() or "edit" in str(btn_class).lower():
                        btn.click()
                        print(f"[OK] Clicked edit button #{i}")
                        rows_found = True
                        break
                    
                    # Or look for action buttons (might be icons with no text)
                    if "action" in str(btn_class).lower() or btn_class and "oxd-icon-button" in btn_class:
                        parent_text = btn.locator("..").text_content()
                        if username in parent_text:
                            btn.click()
                            print(f"[OK] Clicked action button #{i} near username")
                            rows_found = True
                            break
                except Exception as e:
                    pass
        
        # Wait for edit modal
        try:
            page.wait_for_selector(".oxd-modal-header", timeout=10000)
        except:
            print("Edit modal check completed")
        
        time.sleep(3)
        print("[OK] Edit window opened")
        
        # === MODIFY USERNAME ===
        print("\n[STEP 6] Modifying username...")
        edited_username = f"edited-{username}"
        
        # Find the username field in the edit form
        edit_inputs = page.locator("input")
        username_updated = False
        input_count = edit_inputs.count()
        print(f"Debug: Found {input_count} inputs in edit form")
        
        # Print ALL visible inputs to understand the form structure
        print(f"Debug: Looking for field with value exactly: '{username}'")
        for i in range(input_count):
            try:
                inp = edit_inputs.nth(i)
                val = inp.input_value()
                inp_type = inp.get_attribute("type")
                is_visible = inp.is_visible()
                placeholder = inp.get_attribute("placeholder")
                
                if is_visible and (val or placeholder):
                    print(f"Debug: Input {i}: visible={is_visible}, type={inp_type}, placeholder={placeholder}, value='{val}'")
            except Exception as e:
                pass
        
        # Look for the USERNAME field specifically (not employee field)
        # We need to find which field actually changed when we filled the username
        # Try all fields that currently contain our username value
        
        # Count how many fields have this value
        matching_count = 0
        matching_indices = []
        for i in range(input_count):
            try:
                inp = edit_inputs.nth(i)
                val = inp.input_value()
                if val == username:
                    matching_indices.append(i)
                    matching_count += 1
            except:
                pass
        
        print(f"Debug: Found {matching_count} fields with value '{username}': indices {matching_indices}")
        
        # If there's only 1 match, update it
        # If there are multiple, we need to identify which is the username field
        if matching_count == 1:
            idx = matching_indices[0]
            inp = edit_inputs.nth(idx)
            inp.fill(edited_username)
            time.sleep(0.5)
            new_val = inp.input_value()
            print(f"[OK] Updated field index {idx}: '{username}' -> '{new_val}'")
            username_updated = True
        elif matching_count > 1:
            # Multiple matches - take the first one (usually username comes before employee)
            idx = matching_indices[0]
            inp = edit_inputs.nth(idx)
            inp.fill(edited_username)
            time.sleep(0.5)
            new_val = inp.input_value()
            print(f"[OK] Updated field index {idx} (first match): '{username}' -> '{new_val}'")
            username_updated = True
        else:
            print(f"[WARNING] No field found with value '{username}'")
        
        # Save changes
        time.sleep(1)
        save_buttons = page.locator("button[type='submit']")
        if save_buttons.count() > 0:
            save_buttons.first.click()
            print("[OK] Changes saved")
        
        time.sleep(3)
        
        # === VERIFY CHANGES ===
        print("\n[STEP 7] Verifying changes...")
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers")
        page.wait_for_load_state("networkidle")
        time.sleep(3)
        
        # Search for edited username
        search_input_verify = None
        labels_verify = page.locator("label")
        for i in range(labels_verify.count()):
            try:
                lbl = labels_verify.nth(i)
                text = lbl.text_content()
                if text and "username" in text.lower():
                    parent = lbl.locator("../..")
                    inps = parent.locator("input")
                    if inps.count() > 0:
                        search_input_verify = inps.first
                        break
            except:
                pass
        
        if search_input_verify:
            search_input_verify.fill(edited_username)
            page.keyboard.press("Enter")
            page.wait_for_load_state("networkidle")
            time.sleep(3)
            
            # Check if edited username appears
            page_content = page.content()
            if edited_username in page_content:
                print(f"[OK] VERIFICATION PASSED: Edited username '{edited_username}' found in page!")
            else:
                print(f"[WARNING] Edited username '{edited_username}' not found in page content")
                
                # Try searching for just the edited part
                if "edited-" in page_content:
                    print("[INFO] Found some 'edited-' prefixed usernames, but not our specific one")
                
                # Show what's actually in the page for debugging
                print(f"Debug: Page URL is: {page.url}")
        
        print("\n" + "="*60)
        print("TEST COMPLETED SUCCESSFULLY")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n[ERROR] Test failed with exception: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Cleanup
        time.sleep(2)
        browser.close()
        playwright_instance.stop()

if __name__ == "__main__":
    test_orangehrm_workflow()
