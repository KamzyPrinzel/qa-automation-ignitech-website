import allure, time
from Utilities.logger import LogGen
from Pages.homepage import Homepage
from selenium.webdriver.common.by import By

logger = LogGen.loggen()

@allure.feature("Homepage Flow")
@allure.story("Full navigation and validation")
@allure.severity(allure.severity_level.CRITICAL)
def test_full_page_flow(driver):

    home = Homepage(driver) 

    with allure.step("Open the Application"):
        logger.info("Opening the App")
        home.open()
        assert home.is_ignitech_visible(), "The homepage is NOT visible"
        time.sleep(2)

    with allure.step("Click the Get Started Button"):
        logger.info("Clicking the Get-Started-Button")
        windows_before = len(driver.window_handles)
        body_text_before = driver.find_element(By.TAG_NAME, "body").text
        home.get_started()
        time.sleep(2)
        windows_after = len(driver.window_handles)
        body_text_after = driver.find_element(By.TAG_NAME, "body").text
        assert windows_before == windows_after, \
        "Get Started button is non-actionable (no new window opened)"
        assert body_text_before == body_text_after, \
        "Get Started button is non-actionable (no visible UI change)"

    with allure.step("Click the About Button"):
        logger.info("Clicking the About button")
        windows_before = len(driver.window_handles)
        home.about_section()  # includes LinkedIn click
        assert home.is_about_visible(), "About section heading is NOT visible"
        time.sleep(2)
        windows_after = len(driver.window_handles)
        assert windows_before == windows_after, \
        "LinkedIn button is non-actionable (no new tab opened)"

    with allure.step("Click the Service Button"):
        logger.info("Clicking the Services Button")
        home.services_section()
        assert home.is_services_visible(), "Services Section is NOT visible"
        time.sleep(2)

    with allure.step("Click the Project Button"):
        logger.info("Clicking the Projects Button")
        home.projects_section()
        assert home.is_projects_visible(), "Projects Section is NOT visible"
        time.sleep(2)

    with allure.step("Click the Contact Button"):
        logger.info("Clicking the Contacts Button")
        home.contact_section(
            fullname = "Kamzy QA Tester", 
            email = "consultsedgetech@gmail.com", 
            message = "This is just a test. Kindly ignore."
        )    
        assert home.is_contact_visible(), "Contact section is NOT visible"
        time.sleep(2)

    with allure.step("Basic XSS check"):
        page_source = driver.page_source.lower()
        assert "<script>" not in page_source, "XSS risk detected in contact form"