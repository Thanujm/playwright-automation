class ResultsPage:
    def __init__(self, page):
        self.page = page
        self.boat_filter = "//span[text()='boAt']"
        self.price_filter = "//span[contains(text(),'Up to ₹')]"
        self.first_product = "(//a[@class='a-link-normal s-no-outline'])[1]"

    def apply_boat_filter(self):
        self.page.locator(self.boat_filter).click()
        self.page.wait_for_selector("div.s-main-slot div.s-result-item")

    def apply_price_filter(self):
        self.page.locator(self.price_filter).click()

    def open_first_product(self):
        self.page.wait_for_selector(self.first_product)
        with self.page.context.expect_page() as new_tab:
            self.page.locator(self.first_product).click()
        return new_tab.value
