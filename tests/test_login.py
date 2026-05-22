from pages.login_page import LoginPage

def test_login(page):

    login = LoginPage(page)

    login.open_url()

    login.login("standard_user", "secret_sauce")

    assert "inventory" in page.url

    page.screenshot(path="screenshots/login_success.png")