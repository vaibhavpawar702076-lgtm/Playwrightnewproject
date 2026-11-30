from playwright.sync_api import Page


class RegistrationPage:

    def __init__(self,page:Page):
        self.page = page
        self.register_link = self.page.locator("a[href='https://automation.credence.in/register']")
        self.name_input = self.page.locator("#name")
        self.email_input = self.page.locator("#email")
        self.password_input = self.page.locator("#password")
        self.confirm_pass_input = self.page.locator("#password-confirm")
        self.register_button = self.page.locator("button[type='submit']")
        self.confirm_register_msg = self.page.locator("body > div:nth-child(2) > div:nth-child(1) > p:nth-child(2)")

    def click_register_link(self):
        try:
            self.register_link.click()
        except Exception as e:
            print(f"clicking Register link failed : {e}")



    def fill_username(self,username):
        try:
             self.name_input.fill(username)
        except Exception as e:
            print(f"entering username failed : {e}")

    def fill_email(self,email):
        try:
            self.email_input.fill(email)
        except Exception as e:
            print(f"entering Email failed : {e}")

    def fill_password(self,password):
        try:
            self.password_input.fill(password)
        except Exception as e:
            print(f"entering Password failed : {e}")


    def fill_confirm_password(self,password):
        try:
            self.confirm_pass_input.fill(password)
        except Exception as e:
            print(f"entering confirm Password failed : {e}")

    def click_register_button(self):
        try:
            self.register_button.click()
        except Exception as e:
            print(f"clicking Register Button failed : {e}")




















