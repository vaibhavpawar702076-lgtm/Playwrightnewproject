
from playwright.sync_api import Page

class LoginPage:

    def __init__(self,page:Page):
        self.page = page
        self.login_button_link = self.page.locator("a[href='https://automation.credence.in/login']")
        self.email_input = self.page.locator("#email")
        self.password_input = self.page.locator("#password")
        self.login_button = self.page.locator("button[type='submit']")
        self.conform_login = self.page.locator("a[role='button']")
        self.logout_button = self.page.locator("a[href='https://automation.credence.in/logout']")
        self.login_error_massage = self.page.locator("span[class='help-block'] strong")


    def click_login_page_link(self):
        try:
            self.login_button_link.click()
        except Exception as e :
            print(f"Login button link is failing : {e}")


    def enter_Email(self,email):
        try:
            self.email_input.fill(email)
        except Exception as e :
            print(f"Entering Email is failing : {e}")
            raise

    def enter_password(self,password):
        try:
            self.password_input.fill(password)
        except Exception as e:
            print(f"Entering Password is failing : {e}")
            raise

    def click_login_button(self):
        try:
            self.login_button.click()
        except Exception as e:
            print(f"Clicking Login Button is failing : {e}")
            raise

    def click_username_dropdown(self):
        try:
            self.conform_login.click()
        except Exception as e:
            print(f"Clicking username dropdown is failing : {e}")
            raise

    def click_logout_dropdown(self):
        try:
            self.logout_button.click()
        except Exception as e:
            print(f"Clicking Logout dropdown is failing : {e}")
            raise

