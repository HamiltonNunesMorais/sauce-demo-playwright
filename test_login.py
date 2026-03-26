import pytest
from playwright.sync_api import sync_playwright, expect

def test_login_saucedemo():
    with sync_playwright() as p:
        # Usamos slow_mo em vez de time.sleep para ver o teste sem travar o código
        browser = p.chromium.launch(headless=False, slow_mo=1000) 
        context = browser.new_context()
        page = context.new_page()
        
        page.goto("https://www.saucedemo.com/")
        
        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")
        
        btn_product = page.locator(".title") # Usei a classe do título pra variar
        
        # Agora pegamos o texto real para o print
        texto_real = btn_product.inner_text()
        print(f'\n[LOG] Validando se o cabeçalho "{texto_real}" apareceu na tela.')
        
        # O expect já tem um "sleep inteligente" de 5 segundos embutido!
        expect(btn_product).to_have_text("Products")
        
        browser.close()