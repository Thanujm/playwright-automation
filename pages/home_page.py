class HomePage:
    def __init__(self, page):
        self.page = page
        self.url = "https://www.amazon.in/"
        self.search_box = self.page.get_by_role("searchbox", name="Search Amazon.in")
        self.location_popup = "input[name='glowDoneButton']"

    def open(self):
        self.page.goto(self.url)

        try:
            self.page.click(self.location_popup, timeout=2000)
        except:
            pass

    def search_product(self, product):
        self.search_box.fill(product)
        self.search_box.press("Enter")
