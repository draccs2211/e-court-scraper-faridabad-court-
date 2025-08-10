# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select, WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException
# import time

# def get_case_details():
#     options = webdriver.ChromeOptions()
#     options.add_argument("--start-maximized")
#     options.add_argument("--disable-blink-features=AutomationControlled")
#     options.add_experimental_option("excludeSwitches", ["enable-automation"])
#     options.add_experimental_option('useAutomationExtension', False)
#     options.add_argument("--disable-extensions")
#     options.add_argument("--no-sandbox")
#     options.add_argument("--disable-dev-shm-usage")
#     options.add_argument("--disable-gpu")
#     options.add_argument("--disable-logging")
#     options.add_argument("--disable-dev-tools")
#     options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
#     driver = webdriver.Chrome(options=options)
#     driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
#     print("🔍 Fetching case: Civil Suit 123/2023\n")
    
#     try:
#         # Load the main page
#         driver.set_page_load_timeout(30)
#         driver.get("https://services.ecourts.gov.in/ecourtindia_v6/")
#         print("📄 Loaded eCourts homepage")
#         time.sleep(5)
        
#         # Click Case Status tab
#         try:
#             case_status_tab = WebDriverWait(driver, 15).until(
#                 EC.element_to_be_clickable((By.LINK_TEXT, "Case Status"))
#             )
#             driver.execute_script("arguments[0].click();", case_status_tab)
#             print("✅ Clicked Case Status tab")
#             time.sleep(3)
#         except TimeoutException:
#             print("ℹ️ Case Status tab not found, proceeding anyway...")
        
#         # Wait for state dropdown
#         state_element = WebDriverWait(driver, 15).until(
#             EC.presence_of_element_located((By.ID, "sess_state_code"))
#         )
#         print("✅ State dropdown found")
        
#         # Select State (Haryana)
#         state_dropdown = Select(state_element)
#         state_dropdown.select_by_visible_text("Haryana")
#         print("✅ State 'Haryana' selected")
        
#         # Trigger state change event
#         driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", state_element)
#         time.sleep(3)  # Wait for districts to load
        
#         # Wait for district dropdown - using the CORRECT ID we discovered
#         district_element = WebDriverWait(driver, 15).until(
#             EC.presence_of_element_located((By.ID, "sess_dist_code"))
#         )
#         print("✅ District dropdown found")
        
#         # Wait for district options to be populated
#         WebDriverWait(driver, 15).until(
#             lambda driver: len(Select(driver.find_element(By.ID, "sess_dist_code")).options) > 1
#         )
        
#         # Select District (Faridabad)
#         district_dropdown = Select(district_element)
        
#         print("📍 Available districts:")
#         district_options = []
#         for option in district_dropdown.options:
#             option_text = option.text.strip()
#             if option_text and option_text.lower() != "select district":
#                 district_options.append(option_text)
#                 print(f" - {option_text}")
        
#         # Find and select Faridabad
#         faridabad_found = False
#         for district in district_options:
#             if "faridabad" in district.lower():
#                 district_dropdown.select_by_visible_text(district)
#                 print(f"✅ District '{district}' selected")
#                 faridabad_found = True
#                 break
        
#         if not faridabad_found:
#             print("⚠️ Faridabad not found, selecting first available district for testing")
#             district_dropdown.select_by_index(1)  # Select first non-placeholder option
#             selected_district = district_dropdown.first_selected_option.text
#             print(f"✅ Selected '{selected_district}' for testing")
        
#         # Trigger district change event
#         driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", district_element)
#         time.sleep(3)  # Wait for courts to load
        
#         # Wait for court complex dropdown - using the CORRECT ID we discovered
#         try:
#             court_element = WebDriverWait(driver, 15).until(
#                 EC.presence_of_element_located((By.ID, "court_complex_code"))
#             )
#             print("✅ Court complex dropdown found")
            
#             # Wait for court options to be populated
#             WebDriverWait(driver, 15).until(
#                 lambda driver: len(Select(driver.find_element(By.ID, "court_complex_code")).options) > 1
#             )
            
#             court_dropdown = Select(court_element)
            
#             print("\n🏛️ Available courts:")
#             court_options = []
#             for option in court_dropdown.options:
#                 option_text = option.text.strip()
#                 if option_text and "select" not in option_text.lower():
#                     court_options.append(option_text)
#                     print(f" - {option_text}")
            
#             # Select first available court
#             if court_options:
#                 court_dropdown.select_by_index(1)  # Select first non-placeholder option
#                 selected_court = court_dropdown.first_selected_option.text
#                 print(f"✅ Court '{selected_court}' selected")
            
#             # Trigger court change event
#             driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", court_element)
#             time.sleep(2)
            
#         except TimeoutException:
#             print("⚠️ Court dropdown not found or not populated")
#             court_options = ["Court loading failed"]
#             selected_court = "Unknown"
        
#         # Now let's check for court establishment dropdown
#         try:
#             court_est_element = WebDriverWait(driver, 10).until(
#                 EC.presence_of_element_located((By.ID, "court_est_code"))
#             )
#             print("✅ Court establishment dropdown found")
            
#             # Wait for court establishment options to be populated
#             WebDriverWait(driver, 10).until(
#                 lambda driver: len(Select(driver.find_element(By.ID, "court_est_code")).options) > 1
#             )
            
#             court_est_dropdown = Select(court_est_element)
            
#             print("\n🏛️ Available court establishments:")
#             court_est_options = []
#             for option in court_est_dropdown.options:
#                 option_text = option.text.strip()
#                 if option_text and "select" not in option_text.lower():
#                     court_est_options.append(option_text)
#                     print(f" - {option_text}")
            
#             # Select first available court establishment
#             if court_est_options:
#                 court_est_dropdown.select_by_index(1)
#                 selected_court_est = court_est_dropdown.first_selected_option.text
#                 print(f"✅ Court establishment '{selected_court_est}' selected")
            
#         except TimeoutException:
#             print("ℹ️ Court establishment dropdown not found or not populated")
#             selected_court_est = "Not required"
        
#         print("\n🎯 FORM SETUP COMPLETE!")
#         print("💡 Ready for case number input and search")
        
#         # Let's also check what case types are available
#         try:
#             case_type_element = driver.find_element(By.ID, "case_type")
#             case_type_dropdown = Select(case_type_element)
            
#             print("\n📋 Available case types:")
#             for option in case_type_dropdown.options:
#                 option_text = option.text.strip()
#                 if option_text:
#                     print(f" - {option_text}")
#         except:
#             print("ℹ️ Case type dropdown not accessible")
        
#         # Take success screenshot
#         try:
#             driver.save_screenshot("ecourts_form_ready.png")
#             print("📸 Success screenshot saved as 'ecourts_form_ready.png'")
#         except:
#             pass
        
#         return {
#             "status": "Success",
#             "message": "Form setup completed successfully",
#             "state": "Haryana",
#             "district": district_options[0] if faridabad_found else selected_district if 'selected_district' in locals() else "Unknown",
#             "court_complex": selected_court if 'selected_court' in locals() else "Unknown",
#             "court_establishment": selected_court_est if 'selected_court_est' in locals() else "Unknown",
#             "total_districts": len(district_options),
#             "total_courts": len(court_options) if 'court_options' in locals() else 0,
#             "form_ready": True
#         }
        
#     except Exception as e:
#         print(f"❌ Scraping failed: {str(e)}")
        
#         try:
#             driver.save_screenshot("ecourts_setup_error.png")
#             print("📸 Error screenshot saved")
#         except:
#             pass
        
#         return {
#             "status": "Failed",
#             "error": str(e)
#         }
        
#     finally:
#         print("\n🔒 Browser will close in 15 seconds (time to see results)...")
#         time.sleep(15)
#         try:
#             driver.quit()
#         except:
#             pass

# def main():
#     """Main function to run the scraper"""
#     print("🚀 Starting eCourts Case Search Form Setup...\n")
#     result = get_case_details()
    
#     print("\n📊 SETUP RESULT:")
#     print("=" * 50)
#     for key, value in result.items():
#         print(f"{key.title().replace('_', ' ')}: {value}")
#     print("=" * 50)
    
#     if result.get("status") == "Success":
#         print("\n🎉 SUCCESS! The form is now ready for:")
#         print("   1. Case number input")
#         print("   2. Case type selection")
#         print("   3. Search execution")
#         print("   4. Results parsing")

# if __name__ == "__main__":
#     main()




from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.action_chains import ActionChains
import time
import json
from datetime import datetime

def get_case_details(case_number, case_type="Civil Suit", year="2023"):
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    
    # Add these additional options to prevent common errors
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    
    try:
        driver = webdriver.Chrome(options=options)
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    except Exception as e:
        print(f"❌ Failed to start ChromeDriver: {str(e)}")
        return {
            "status": "Failed",
            "error": f"ChromeDriver startup failed: {str(e)}",
            "case_number": case_number,
            "case_type": case_type,
            "year": year,
            "timestamp": datetime.now().isoformat()
        }
    
    print(f"🔍 Fetching case: {case_type} {case_number}/{year}\n")
    
    try:
        # Load the main page with retries
        for attempt in range(3):
            try:
                driver.get("https://services.ecourts.gov.in/ecourtindia_v6/")
                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.TAG_NAME, "body"))
                )
                print("📄 Loaded eCourts homepage")
                break
            except Exception as e:
                if attempt == 2:
                    raise
                print(f"⚠️ Failed to load homepage (attempt {attempt+1}), retrying...")
                time.sleep(3)
        
        # Click Case Status tab
        try:
            case_status_tab = WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable((By.LINK_TEXT, "Case Status"))
            )
            case_status_tab.click()
            print("✅ Clicked Case Status tab")
            time.sleep(2)
        except:
            print("ℹ️ Case Status tab not found or already on correct page")
        
        # Select State (Haryana)
        state_element = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.ID, "sess_state_code"))
        )
        Select(state_element).select_by_visible_text("Haryana")
        print("✅ State 'Haryana' selected")
        time.sleep(2)  # Wait for AJAX
        
        # Select District (Faridabad)
        district_element = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.ID, "sess_dist_code"))
        )
        WebDriverWait(driver, 10).until(
            lambda driver: len(Select(district_element).options) > 1
        )
        Select(district_element).select_by_visible_text("Faridabad")
        print("✅ District 'Faridabad' selected")
        time.sleep(2)  # Wait for AJAX
        
        # Select Court Complex
        court_element = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.ID, "court_complex_code"))
        )
        WebDriverWait(driver, 10).until(
            lambda driver: len(Select(court_element).options) > 1
        )
        Select(court_element).select_by_visible_text("District Court, Faridabad")
        print("✅ Court 'District Court, Faridabad' selected")
        time.sleep(3)  # Wait for search options to load
        
        # === SWITCHING TO CASE NUMBER FORM ===
        print("\n🎯 === SWITCHING TO CASE NUMBER OPTION ===")
        
        # Wait for the search form to load completely
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "form[name='caseStatusForm']"))
        )
        
        # Take screenshot before switching
        driver.save_screenshot(f"before_switch_{datetime.now().strftime('%H%M%S')}.png")
        
        # The radio buttons are typically in a div with class "search-opt" or similar
        # Try multiple ways to find the Case Number radio button
        case_number_radio = None
        radio_selectors = [
            ("css", "input[type='radio'][name='search_type'][value='CNR']"),  # Most specific
            ("css", "input[type='radio'][value='CNR']"),
            ("css", "input[type='radio'][name='search_type']:nth-of-type(2)"),  # Second radio
            ("xpath", "//input[@type='radio' and contains(@value, 'Case')]"),
            ("xpath", "//input[@type='radio' and contains(@name, 'search')][2]")
        ]
        
        for selector_type, selector in radio_selectors:
            try:
                if selector_type == "css":
                    case_number_radio = driver.find_element(By.CSS_SELECTOR, selector)
                else:
                    case_number_radio = driver.find_element(By.XPATH, selector)
                
                if case_number_radio:
                    print(f"✅ Found Case Number radio with {selector_type}: {selector}")
                    break
            except:
                continue
        
        if not case_number_radio:
            print("❌ Could not find Case Number radio button automatically")
            print("🔧 Please manually click the 'Case Number' radio button in the browser")
            input("⏳ Press Enter AFTER clicking 'Case Number' radio button...")
        else:
            # Scroll to the radio button
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", case_number_radio)
            time.sleep(1)
            
            # Click using JavaScript to avoid interception
            driver.execute_script("arguments[0].click();", case_number_radio)
            print("✅ Clicked Case Number radio button")
            
            # Wait for form to switch (look for case number input)
            try:
                WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.ID, "case_no"))
                )
                print("✅ Case Number form is now active")
            except:
                print("⚠️ Case number input not found - form may not have switched")
        
        # === FILLING CASE DETAILS ===
        print("\n📝 === FILLING CASE DETAILS ===")
        
        # Case Type
        try:
            case_type_dropdown = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.ID, "case_type"))
            )
            Select(case_type_dropdown).select_by_visible_text(case_type)
            print(f"✅ Selected case type: {case_type}")
        except Exception as e:
            print(f"⚠️ Could not select case type {case_type}: {str(e)}")
        
        # Case Number
        try:
            case_no_input = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.ID, "case_no"))
            )
            case_no_input.clear()
            case_no_input.send_keys(case_number)
            print(f"✅ Entered case number: {case_number}")
        except Exception as e:
            print(f"⚠️ Could not enter case number {case_number}: {str(e)}")
        
        # Year
        try:
            year_dropdown = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.ID, "rgyear"))
            )
            Select(year_dropdown).select_by_visible_text(year)
            print(f"✅ Selected year: {year}")
        except Exception as e:
            print(f"⚠️ Could not select year {year}: {str(e)}")
        
        # Handle Captcha if present
        try:
            captcha_img = driver.find_element(By.XPATH, "//img[contains(@src, 'captcha')]")
            if captcha_img.is_displayed():
                print("⚠️ Captcha detected - manual input required")
                input("⏳ Press Enter AFTER solving captcha in browser...")
        except:
            print("ℹ️ No captcha detected")
        
        # === SUBMIT SEARCH ===
        print("\n🔍 === SUBMITTING SEARCH ===")
        
        # Try to find and click the submit button
        submit_clicked = False
        submit_selectors = [
            ("id", "btSubmitCase"),
            ("css", "input[type='submit'][value='Go']"),
            ("css", "button[type='submit']"),
            ("xpath", "//input[@type='submit' and contains(@value, 'Search')]"),
            ("xpath", "//button[contains(text(), 'Search')]")
        ]
        
        for selector_type, selector in submit_selectors:
            try:
                if selector_type == "id":
                    submit_btn = driver.find_element(By.ID, selector)
                elif selector_type == "css":
                    submit_btn = driver.find_element(By.CSS_SELECTOR, selector)
                else:
                    submit_btn = driver.find_element(By.XPATH, selector)
                
                if submit_btn.is_displayed() and submit_btn.is_enabled():
                    driver.execute_script("arguments[0].scrollIntoView();", submit_btn)
                    time.sleep(1)
                    submit_btn.click()
                    print(f"✅ Search submitted using {selector_type}: {selector}")
                    submit_clicked = True
                    break
            except:
                continue
        
        if not submit_clicked:
            print("❌ Could not find submit button - manual intervention needed")
            input("⏳ Press Enter AFTER manually submitting search...")
        
        # === PROCESS RESULTS ===
        print("\n📊 === PROCESSING RESULTS ===")
        
        # Wait for results to load
        try:
            WebDriverWait(driver, 20).until(
                EC.or_(
                    EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Case Details')]")),
                    EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'No Record Found')]"))
                )
            )
            
            # Check for no records
            try:
                no_record = driver.find_element(By.XPATH, "//*[contains(text(), 'No Record Found')]")
                if no_record:
                    return {
                        "status": "No Record Found",
                        "case_number": case_number,
                        "case_type": case_type,
                        "year": year,
                        "timestamp": datetime.now().isoformat()
                    }
            except:
                pass
            
            # Extract case details
            case_data = {
                "status": "Success",
                "details": {},
                "case_number": case_number,
                "case_type": case_type,
                "year": year,
                "timestamp": datetime.now().isoformat()
            }
            
            # Get all tables with case information
            tables = driver.find_elements(By.TAG_NAME, "table")
            for table in tables:
                try:
                    rows = table.find_elements(By.TAG_NAME, "tr")
                    for row in rows:
                        cells = row.find_elements(By.TAG_NAME, "td")
                        if len(cells) >= 2:
                            key = cells[0].text.strip().replace(":", "")
                            value = cells[1].text.strip()
                            if key and value:
                                case_data["details"][key] = value
                except:
                    continue
            
            print(f"📋 Extracted {len(case_data['details'])} case details")
            return case_data
            
        except TimeoutException:
            print("⚠️ Results page didn't load in time")
            driver.save_screenshot("timeout_results.png")
            return {
                "status": "Timeout",
                "error": "Results page didn't load",
                "case_number": case_number,
                "case_type": case_type,
                "year": year,
                "timestamp": datetime.now().isoformat()
            }
            
    except Exception as e:
        print(f"❌ Script failed: {str(e)}")
        driver.save_screenshot(f"error_{datetime.now().strftime('%H%M%S')}.png")
        return {
            "status": "Failed",
            "error": str(e),
            "case_number": case_number,
            "case_type": case_type,
            "year": year,
            "timestamp": datetime.now().isoformat()
        }
        
    finally:
        print("\n🔒 Keeping browser open for 20 seconds for inspection...")
        time.sleep(20)
        driver.quit()

if __name__ == "__main__":
    print("🚀 Starting eCourts Case Search with Robust Form Handling\n")
    
    case_num = input("Enter case number (default: 123): ").strip() or "123"
    case_type_input = input("Enter case type (default: Civil Suit): ").strip() or "Civil Suit"
    year_input = input("Enter year (default: 2023): ").strip() or "2023"
    
    result = get_case_details(case_num, case_type_input, year_input)
    
    print("\n📊 FINAL RESULT:")
    print("=" * 60)
    print(json.dumps(result, indent=2))
    print("=" * 60)
    
    # Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"case_result_{timestamp}.json"
    with open(filename, "w") as f:
        json.dump(result, f, indent=2)
    print(f"\n💾 Results saved to {filename}")