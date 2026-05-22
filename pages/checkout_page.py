class CheckoutPage:

    def __init__(self, page):
        self.page = page

    def fill_details(self, first, last, zip_code):
        self.page.fill("#first-name", first)
        self.page.fill("#last-name", last)
        self.page.fill("#postal-code", zip_code)
        self.page.click("#continue")

    def finish_order(self):
        self.page.click("#finish")

    def success_message(self):
        # Get text and convert to UPPER CASE to match test
        return self.page.locator(".complete-header").text_content().strip().upper()