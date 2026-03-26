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
        page.fill("#password", "132323")  # Senha incorreta para testar login inválido
        page.click("#login-button")
        
        btn_error = page.locator('h3[data-test="error"]')
        texto_real = btn_error.inner_text()
        print(f'\n[LOG] Validando o erro: "{texto_real}"')
        
        # O expect já tem um "sleep inteligente" de 5 segundos embutido!
        expect(btn_error).to_have_text("meu texto errado")  # Texto incorreto para forçar a falha do teste
        
        context.close()
        browser.close()