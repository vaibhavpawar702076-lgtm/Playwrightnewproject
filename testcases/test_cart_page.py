from playwright.sync_api import expect

from pages.cart_page import CartPage
from config import Config



def test_cart_page(page):

    cart_page = CartPage(page)

    cart_page.add_product_in_cart(Config.product1)
    cart_page.click_add_to_cart_button()
    expect(cart_page.confirm_massage).to_have_text("Item was added to your cart!")
    cart_page.click_shop_button()
    cart_page.add_product_in_cart(Config.product2)
    cart_page.click_add_to_cart_button()
    expect(cart_page.confirm_massage).to_have_text("Item was added to your cart!")
    cart_page.select_quantity1("2")
    expect(cart_page.quantity_box1).to_have_value("2")
    expect(cart_page.confirm_massage).to_have_text("Quantity was updated successfully!")
    cart_page.select_quantity2("3")
    expect(cart_page.confirm_massage).to_have_text("Quantity was updated successfully!")
    cart_page.click_remove_button()
    expect(cart_page.confirm_massage).to_have_text("Item has been removed!")
    cart_page.click_empty_cart_button()
    expect(cart_page.confirm_massage).to_have_text("Your cart has been cleared!")











