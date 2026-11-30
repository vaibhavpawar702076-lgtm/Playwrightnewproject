from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.shop_item_locater = "div .row h3"
        self.add_to_cart_button = self.page.locator("input[value='Add to Cart']")
        self.confirm_massage = self.page.locator(".alert.alert-success")
        self.shop_button = self.page.locator("//a[normalize-space()='Shop']")
        self.quantity_box1 = self.page.locator("(//select[@class='quantity'])[1]")
        self.quantity_box2 = self.page.locator("(//select[@class='quantity'])[2]")
        self.empty_cart_button = self.page.locator("input[value='Empty Cart']")
        self.remove_button = self.page.locator("(//input[@value='Remove'])[2]")

    def add_product_in_cart(self, product_name):
        try:
            products = self.page.locator(self.shop_item_locater)
            count = products.count()

            for i in range(count):
                name = products.nth(i).inner_text().strip()
                if name == product_name:
                   products.nth(i).click()
                   break
        except Exception as e:
            print(f"Add product In cart failing : {e}")


    def click_add_to_cart_button(self):
        try:
            self.add_to_cart_button.click()
        except Exception as e:
            print(f"clicking add to cart button failing : {e}")

    def click_shop_button(self):
        try:
            self.shop_button.click()
        except Exception as e:
            print(f"clicking Shop button failing : {e}")

    def select_quantity1(self,quantity1):
        try:
            self.quantity_box1.select_option(label=quantity1)
        except Exception as e:
            print(f"Selecting quantity1 failing : {e}")

    def select_quantity2(self,quantity2):
        try:
            self.quantity_box2.select_option(label=quantity2)
        except Exception as e:
            print(f"Selecting quantity2 failing : {e}")


    def click_remove_button(self):
        try:
            self.remove_button.click()
        except Exception as e:
            print(f"clicking remove button failing : {e}")

    def click_empty_cart_button(self):
        try:
            self.empty_cart_button.click()
        except Exception as e:
            print(f"clicking Empty cart button failing : {e}")



