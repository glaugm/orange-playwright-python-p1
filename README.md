# orange-playwright-python-p1

Projeto de automação de testes E2E utilizando **Python**, **Playwright** e **Pytest**, estruturado com o padrão **Page Object Model (POM)**, tendo como aplicação alvo o [OrangeHRM Demo](https://opensource-demo.orangehrmlive.com/).

## Estrutura do projeto

```text
orange-playwright-python-p1/
├── pages/
│   ├── login_page.py      # Mapeamento e ações da tela de Login
│   └── reset_page.py      # Mapeamento e ações da tela de Recuperação de Senha
├── tests/
│   ├── test_login.py      # Cenários de login
│   └── test_reset.py      # Cenários de recuperação de senha
├── .gitignore
├── pytest.ini
└── requirements.txt