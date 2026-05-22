class ProductsPage:

    def __init__(self, page):
        self.page = page

    def add_backpack(self):
        self.page.click("#add-to-cart-sauce-labs-backpack")

    def add_bike_light(self):
        self.page.click("#add-to-cart-sauce-labs-bike-light")

    def open_cart(self):
        self.page.click(".shopping_cart_link")

    def get_title(self):
        return self.page.locator(".title").text_content()