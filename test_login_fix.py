import pytest
from playwright.sync_api import Page, expect


def test_login_saucedemo(page: Page):
    print("\n[LOG] Iniciando o teste de login no SauceDemo.")
    page.goto("https://www.saucedemo.com/")

    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    
    header = page.locator(".title")
    text_inside_header = header.inner_text()
    print(f'\n[LOG] Validando se o cabeçalho "{text_inside_header}" apareceu na tela.')
    
    expect(header).to_have_text("Products")
    print("\n[LOG] Login realizado com sucesso. Encerrando o teste.")