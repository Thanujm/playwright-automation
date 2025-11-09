import json
import time
from pages.home_page import HomePage
from pages.results_page import ResultsPage
from pages.cart_page import CartPage

def test_amazon_flow(setup_browser):
    page = setup_browser

    with open("data/test_data.json") as f:
        test_data = json.load(f)
    product_name = test_data["product"]

    print("\nOpening Amazon.in")
    home = HomePage(page)
    home.open()

    print("Searching for product:", product_name)
    home.search_product(product_name)

    print("Applying filters")
    results = ResultsPage(page)
    results.apply_boat_filter()
    results.apply_price_filter()

    print("Opening first product in a new tab")
    product_page = results.open_first_product()
    product_page.bring_to_front()

    price = product_page.locator("//span[@class='a-price-whole']").first.inner_text().strip()

    print("Clicking Add to Cart")
    cart = CartPage(product_page)
    cart.add_to_cart()

    print("Add to Cart clicked")
    time.sleep(5)

    print("Product Price:", price)
    page.context.browser.close()