from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
import time

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open_url(self, url):
       self.driver.get(url)

    def click(self, by, locator):
        try:
            # Wait until the element is clickable
            element = self.wait.until(EC.element_to_be_clickable((by, locator)))
            
            # Scroll element into view
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            time.sleep(0.3)  # small pause for animations or sticky headers
            
            try:
                element.click()
            except ElementClickInterceptedException:
                # Fallback to JS click
                self.driver.execute_script("arguments[0].click();", element)
        
        except TimeoutException:
            raise Exception(f"Element not clickable or not found: {locator}")

    def enter_text(self, by, locator, text):
        element = self.wait.until(
            EC.visibility_of_element_located((by, locator))
            )
        element.clear()
        element.send_keys(text)

    def get_text(self, by, locator):
        element = self.wait.until(
            EC.visibility_of_element_located((by, locator))
            )
        return element.text
    
    def is_visible(self, by, locator):
        try:
            self.wait.until(
                EC.visibility_of_element_located((by, locator))
                )
            return True
        except TimeoutException:
            return False
        
    def is_clickable(self, by, locator):
        try:
            self.wait.until(
                EC.element_to_be_clickable((by, locator))
            )
            return True
        except TimeoutException:
            return False