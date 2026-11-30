import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from utilities.data_reader import read_json_data

json_data = read_json_data("D:\\pro\\PlaywrightNewProject\\testdata\\testdata.json")

@pytest.mark.parametrize("testName,email,password,expected",json_data)
def test_login_page(page,testName,email,password,expected):

    login_page = LoginPage(page)

    login_page.click_login_page_link()
    login_page.enter_Email(email)
    login_page.enter_password(password)
    login_page.click_login_button()

    if expected == "success":
       expect(login_page.conform_login).to_have_text("MogelatteRiO")
    else:
        expect(login_page.login_error_massage).to_be_visible()

