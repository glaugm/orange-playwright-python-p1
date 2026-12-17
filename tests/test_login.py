import re
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage

def test_login_com_sucesso(page: Page):
    login_page = LoginPage(page)
    login_page.acessar()
    login_page.fazer_login("Admin", "admin123")

    expect(page).to_have_url(re.compile("dashboard")) 

def test_login_senha_invalida(page: Page):
    login_page = LoginPage(page)
    login_page.acessar()
    login_page.fazer_login("Admin", "senha.errada")
    
    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_contain_text("Invalid credentials")