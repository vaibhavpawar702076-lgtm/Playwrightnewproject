import pytest
from playwright.sync_api import expect

from pages.registration_page import RegistrationPage
from utilities.random_data_util import RandomDataUtil



def test_user_registration(page):

    registration_page = RegistrationPage(page)
    random_data = RandomDataUtil()
    password = random_data.get_password()

    registration_page.click_register_link()
    registration_page.fill_username(random_data.get_username())
    registration_page.fill_email(random_data.get_email())
    registration_page.fill_password(password)
    registration_page.fill_confirm_password(password)
    registration_page.click_register_button()

    confirm_register = registration_page.confirm_register_msg

    expect(confirm_register).to_have_text("A Online Shopping Site for Fashion & Lifestyle in India. India's Fashion Expert brings you a variety of footwear, Clothing, Accessories and lifestyle products.")










