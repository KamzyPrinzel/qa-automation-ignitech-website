from Pages.basepage import BasePage
from selenium.webdriver.common.by import By

class Homepage(BasePage):
    url = "https://ignitech.vercel.app/"
    url_text = (By.XPATH, "//span[@class='text-2xl font-bold text-orange-600']")
    get_started_button = (By.XPATH, "//button[normalize-space()='Get Started']")

    about_menu = (By.LINK_TEXT, "About")
    about_text = (By.XPATH, "//h2[normalize-space()='About Us']")
    linkedIn_button = (By.XPATH, "//button[@class='bg-white/20 hover:bg-white/30 p-3 rounded-lg transition-all']") 

    services_menu = (By.LINK_TEXT, "Services")  
    services_text = (By.XPATH, "//h2[normalize-space()='What We Do']")

    projects_menu = (By.LINK_TEXT, "Projects") 
    projects_text = (By.XPATH, "//h2[normalize-space()='Our Projects']")

    contact_menu = (By.LINK_TEXT, "Contact") 
    contact_text = (By.XPATH, "//h2[normalize-space()='Contact Us']")
    name_field = (By.XPATH,"//input[@placeholder='Your name']") 
    email_field = (By.XPATH, "//input[@placeholder='your.email@example.com']")
    msg_field = (By.XPATH,"//textarea[@placeholder='Tell us about your project']")
    send_msg_btn = (By.XPATH, "//button[normalize-space()='Send Message']")

    def open(self):
        self.open_url(self.url)

    def get_started(self):
        self.click(*self.get_started_button)

    def about_section(self):
        self.click(*self.about_menu)
        self.click(*self.linkedIn_button)

    def services_section(self):
        self.click(*self.services_menu)

    def projects_section(self):
        self.click(*self.projects_menu) 

    def contact_section(self, fullname, email, message):
        self.click(*self.contact_menu)
        self.enter_text(*self.name_field, fullname)
        self.enter_text(*self.email_field, email)
        self.enter_text(*self.msg_field, message)
        self.click(*self.send_msg_btn)

    
    def is_ignitech_visible(self):
        return self.is_visible(*self.url_text)
    
    def is_about_visible(self):
        return self.is_visible(*self.about_text)

    def is_services_visible(self):
        return self.is_visible(*self.services_text)

    def is_projects_visible(self):
        return self.is_visible(*self.projects_text)

    def is_contact_visible(self):
        return self.is_visible(*self.contact_text)