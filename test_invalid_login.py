import pytest
from playwright.sync_api import sync_playwright, expect
import pytest

@pytest.mark.xfail(reason="Este teste deve falhar porque o texto da mensagem de erro não existe na aplicação.")
def test_login_saucedemo():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000) 
        context = browser.new_context()
        page = context.new_page()
        
        page.goto("https://www.saucedemo.com/")
        
        page.fill("#user-name", "standard_user")
        page.fill("#password", "132323")  
        page.click("#login-button")
        
        btn_error = page.locator('h3[data-test="error"]')
        texto_real = btn_error.inner_text()
        print(f'\n[LOG] Validando o erro: "{texto_real}"')
        
        #expect have 5 seconds waiting
        expect(btn_error).to_have_text("meu texto errado")  
        
        context.close()
        browser.close()