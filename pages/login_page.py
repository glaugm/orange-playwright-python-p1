from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
        self.username = page.get_by_role("textbox", name="Username")
        self.password = page.get_by_role("textbox", name="Password")
        self.login = page.get_by_role("button", name="Login")
        self.forgot = page.get_by_text("Forgot your password?")
        self.error_message = page.get_by_role("alert")

    def acessar(self):
        self.page.goto(self.url)

    def fazer_login(self, email: str, senha: str):
        self.username.fill(email)
        self.password.fill(senha)
        self.login.click()

    def clicar_esqueci_senha(self):
        self.forgot.click()  