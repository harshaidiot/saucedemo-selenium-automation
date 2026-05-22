import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class WebAutomationSuite:
    def __init__(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 10) # Explicit wait for stability

    def login_test(self, username, password):
        """Validates the complete authentication flow"""
        print("\n--- Running Test: Login Validation ---")
        self.driver.get("https://www.saucedemo.com/")
        
        try: 
            username_field = self.wait.until(EC.presence_of_element_located((By.ID, "user-name")))
            password_field = self.driver.find_element(By.ID, "password")
            login_button = self.driver.find_element(By.ID, "login-button")
            
            username_field.send_keys(username)
            password_field.send_keys(password)
            login_button.click() 
            assert "inventory" in self.driver.current_url
            print("Login Test Passed: Successfully authenticated and redirected.")
            return True
        except Exception as e:
            print(f"Login Test Failed: {str(e)}")
            self.take_screenshot("login_failure")
            return False

    def product_search_and_cart_test(self):
        """Validates product interaction and UI verification"""
        print("\n--- Running Test: Product UI & Cart Interaction ---")
        try:
            
            inventory_container = self.wait.until(
                EC.visibility_of_element_located((By.CLASS_NAME, "inventory_container"))
            )
            assert inventory_container.is_displayed()
            
            #Select and add an item 
            add_to_cart_btn = self.driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
            add_to_cart_btn.click()
            
            #Validating to 1
            cart_badge = self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
            assert cart_badge.text == "1"
            print("Cart Test Passed: Item added and badge UI updated perfectly.")
            return True
        except Exception as e:
            print(f"Cart Test Failed: {str(e)}")
            self.take_screenshot("cart_failure")
            return False

    def form_validation_test(self, first_name, last_name, zip_code):
        """Validates form data input and checkout flows"""
        print("\n--- Running Test: Checkout Form Validation ---")
        try:
            
            self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
            checkout_btn = self.wait.until(EC.element_to_be_clickable((By.ID, "checkout")))
            checkout_btn.click()
            
            
            self.driver.find_element(By.ID, "first-name").send_keys(first_name)
            self.driver.find_element(By.ID, "last-name").send_keys(last_name)
            self.driver.find_element(By.ID, "postal-code").send_keys(zip_code)
            
            self.driver.find_element(By.ID, "continue").click()
            
            assert "checkout-step-two" in self.driver.current_url
            print("Form Validation Test Passed: Checkout form submitted seamlessly.")
            return True
        except Exception as e:
            print(f"Form Validation Test Failed: {str(e)}")
            self.take_screenshot("form_failure")
            return False

    def take_screenshot(self, test_name):
        """Captures a screenshot on failure for defect reporting"""
        os.makedirs("screenshots", exist_ok=True)
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        filepath = f"screenshots/{test_name}_{timestamp}.png"
        self.driver.save_screenshot(filepath)
        print(f"Saved failure screenshot to: {filepath}")

    def teardown(self):
        """Closes the browser session"""
        self.driver.quit()

if __name__ == "__main__":
    
    suite = WebAutomationSuite()
    try:
        #1st flow
        if suite.login_test("standard_user", "secret_sauce"):
            # 2nd flow
            suite.product_search_and_cart_test()
            #3rd submission flow
            suite.form_validation_test("Harshavardhan", "Palli", "531001")
    finally:
        suite.teardown()