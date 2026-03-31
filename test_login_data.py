import pytest
import json
from playwright.sync_api import sync_playwright, expect

def load_test_data():
    with open('data.json', 'r', encoding='utf-8') as f:
        return json.load(f)

@pytest.mark.parametrize("data", load_test_data())
def test_login_scenarios(data):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()
        print(f"\n[EXECUÇÃO] Cenário: {data['scenario']}")
        page.goto("https://www.saucedemo.com/")
        
       
        page.get_by_placeholder("Username").fill(data['user'])
        page.get_by_placeholder("Password").fill(data['pass'])
        page.get_by_role("button", name="Login").click()
        
        # --- VALIDAÇÕES ---
        if data['scenario'] == "Login Sucesso":
            # Valida o título da página usando a role de heading (cabeçalho)
            expect(page.get_by_text("Products")).to_be_visible()
            # ou mais especifico com a classe 
            # expect(page.locator(".title")).to_have_text("Products")
        else:
            # Valida a mensagem de erro que contém o texto esperado
            error_locator = page.locator("[data-test='error']")
            expect(error_locator).to_contain_text(data['expected'])
            
        browser.close()