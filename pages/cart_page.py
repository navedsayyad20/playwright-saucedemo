class CartPage:

    def __init__(self, page):
        self.page = page

    def verify_product(self, product_name):
        return self.page.locator(f"text={product_name}").is_visible()

    def checkout(self):
        self.page.click("#checkout")