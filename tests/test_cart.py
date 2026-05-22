from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage

def test_add_to_cart(page):

    login = LoginPage(page)
    products = ProductsPage(page)
    cart = CartPage(page)

    login.open_url()

    login.login("standard_user", "secret_sauce")

    products.add_backpack()
    products.add_bike_light()

    products.open_cart()

    assert cart.verify_product("Sauce Labs Backpack")
    assert cart.verify_product("Sauce Labs Bike Light")

    page.screenshot(path="screenshots/cart.png")