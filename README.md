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
```

## Cenários cobertos

### Login (`test_login.py`)
* **Login com sucesso:** valida o redirecionamento para o Dashboard após credenciais válidas.
* **Login com senha inválida:** valida a exibição da mensagem de erro (`Invalid credentials`).

### Recuperação de senha (`test_reset.py`)
* **Solicitação de reset:** valida o envio do formulário de recuperação de senha.
* **Botão Cancel:** valida que o usuário sai da tela de recuperação ao clicar em cancelar.

## Como executar os testes

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
2. Instale os navegadores do Playwright (caso ainda não tenha feito):
   ```bash
   playwright install
   ```
3. Execute a suíte de testes:
   ```bash
   pytest
   ```