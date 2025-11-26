# 📸 Figurinha Album

Projeto educacional desenvolvido em Django para demonstrar vulnerabilidades de segurança (Brute Force) e práticas de desenvolvimento web.

## 🎯 Objetivo

O sistema simula um álbum de figurinhas digital onde usuários podem se cadastrar, fazer login e visualizar sua coleção. O foco é didático, apresentando um formulário de login propositalmente vulnerável a ataques de força bruta para testes com ferramentas como **Hydra** e **Burp Suite**.

## 🚀 Tecnologias

-   **Python 3.10+**
-   **Django 5.x**
-   **SQLite** (Banco de dados simples)
-   **Bootstrap 5** (Interface responsiva)
-   **HTML5 / CSS3** (Design vibrante e moderno)

## 📦 Pré-requisitos

Certifique-se de ter o **Python** instalado em sua máquina.

## 🛠️ Instalação e Execução

Siga os passos abaixo para rodar o projeto localmente:

### 1. Clone ou baixe o projeto
Navegue até a pasta do projeto no seu terminal.

### 2. Crie um Ambiente Virtual (Opcional, mas recomendado)
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as Dependências
```bash
pip install -r requirements.txt
```

### 4. Aplique as Migrações do Banco de Dados
```bash
python manage.py migrate
```

### 5. Inicie o Servidor
```bash
python manage.py runserver
```

O servidor estará rodando em: `http://127.0.0.1:8000/`

## 🔗 Acessando o Sistema

-   **Página Inicial (Redireciona para Login/Album):** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
-   **Cadastro:** [http://127.0.0.1:8000/register/](http://127.0.0.1:8000/register/)
-   **Login:** [http://127.0.0.1:8000/login/](http://127.0.0.1:8000/login/)
-   **Álbum (Requer Login):** [http://127.0.0.1:8000/album/](http://127.0.0.1:8000/album/)

## 🧪 Testes de Segurança (Educacional)

Este projeto foi desenhado para ser vulnerável em:
-   **Login (`/login/`)**: Não possui limitação de tentativas (Rate Limiting) nem CAPTCHA, permitindo ataques de dicionário e força bruta.
-   **Método**: POST
-   **Campos**: `username` (Email) e `password`.

---
**Desenvolvido para fins educacionais.**
