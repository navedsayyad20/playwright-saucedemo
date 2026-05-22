from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_checkout(page):

    login = LoginPage(page)
    products = ProductsPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)

    login.open_url()

    login.login("standard_user", "secret_sauce")

    products.add_backpack()

    products.open_cart()

    cart.checkout()

    checkout.fill_details("Naved", "Sayyad", "440001")

    checkout.finish_order()

    assert "THANK YOU FOR YOUR ORDER" in checkout.success_message()

    page.screenshot(path="screenshots/order_success.png")