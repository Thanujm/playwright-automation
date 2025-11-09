class CartPage:
    def __init__(self, page):
        self.page = page
        self.add_to_cart_button = "//input[@id='add-to-cart-button' or @name='submit.add-to-cart']"
        self.cart_icon = "a#nav-cart"

    def add_to_cart(self):
        self.page.wait_for_selector(self.add_to_cart_button, timeout=20000)
        self.page.locator(self.add_to_cart_button).click()

    def open_cart(self):
        self.page.locator(self.cart_icon).click()
        self.page.wait_for_url("**/cart*", timeout=20000)

    def get_cart_total_price(self):
        subtotal_locators = [
            "//span[contains(@id,'sc-subtotal-amount')]//span",
            "//span[contains(@class,'sc-price') and contains(@class,'a-size-medium')]",
            "//span[contains(@class,'sc-price') and contains(@class,'a-text-bold')]",
            "//span[contains(text(),'Subtotal')]/following::span[contains(@class,'sc-price')]"
        ]

        for locator in subtotal_locators:
            elements = self.page.locator(locator)
            if elements.count() > 0:
                price_text = elements.first.inner_text().strip()
                price = price_text.replace("₹", "").replace(",", "").strip()
                return float(price)

        raise Exception("Could not find cart subtotal on page")