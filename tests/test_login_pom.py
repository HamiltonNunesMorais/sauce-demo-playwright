from playwright.sync_api import Page, expect
from pages.login_page import LoginPage

def test_login_valid_credentials(page: Page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")

    expect(page.locator(".title")).to_have_text("Products")
    print("\n[LOG] Login successful with valid credentials.")
  

def test_login_blocked_credentials(page: Page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("locked_out_user", "secret_sauce")

    error_message = login_page.get_error_locator().inner_text()
    expect(login_page.get_error_locator()).to_contain_text("locked out.")
    print(f"\n[LOG] Login attempt was blocked error: {error_message}")
    