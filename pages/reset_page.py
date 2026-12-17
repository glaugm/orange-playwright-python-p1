from playwright.sync_api import Page

class ResetPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/requestPasswordResetCode"
        self.username = page.get_by_role("textbox", name="Username")
        self.cancel_button = page.get_by_role("button", name="Cancel")
        self.reset_button = page.get_by_role("button", name="Reset Password")
        self.error_message = page.get_by_role("alert")
        
    def acessar(self):
        self.page.goto(self.url)

    def fazer_reset(self, email: str):
        self.username.fill(email)
        self.reset_button.click()

    def clicar_botao_cancel(self, email: str):
        self.username.fill(email)
        self.cancel_button.click()