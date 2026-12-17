from playwright.sync_api import Page, expect
from pages.reset_password_page import ResetPage

def test_reset_email(page: Page):
    login_page = ResetPage(page)
    login_page.acessar()
    login_page.fazer_reset("Admin")
    
    expect(page).to_have_url("https://opensource-demo.orangehrmlive.com/web/index.php/auth/sendPasswordResetFailure")

def test_reset_botao_cancel(page: Page):
    login_page = ResetPage(page)
    login_page.acessar()
    login_page.clicar_botao_cancel("Admin")
    
    expect(page).not_to_have_url("https://opensource-demo.orangehrmlive.com/web/index.php/auth/requestPasswordResetCode")