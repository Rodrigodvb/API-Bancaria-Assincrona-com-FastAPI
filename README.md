# 💰 API Bancária Assíncrona com FastAPI

## 📌 Visão Geral

Este projeto é uma **API bancária assíncrona** construída com **FastAPI**, utilizando:

- ⚡ Programação assíncrona
- 🗄️ Banco de dados SQLite (via SQLAlchemy async)
- 🔐 Autenticação com JWT
- 🧪 Testes automatizados com Pytest

---

## 🏗️ Arquitetura do Projeto

```
fastapi-banking-api/
│
├── app/
│   ├── main.py          # Inicialização da API
│   ├── database.py      # Conexão com o banco
│   ├── models.py        # Modelos ORM
│   ├── schemas.py       # Schemas (Pydantic)
│   ├── crud.py          # Regras de negócio
│   └── auth.py          # Autenticação JWT
│
├── tests/
│   └── test_main.py     # Testes automatizados
│
└── requirements.txt
```

---

## 🔄 Fluxo da Aplicação

```mermaid
flowchart TD
    A[Cliente] --> B[FastAPI]
    B --> C[Auth JWT]
    B --> D[CRUD]
    D --> E[(Banco SQLite)]
```

---

## 🚀 Funcionalidades

### 👤 Usuários
- Registro de usuário
- Login com geração de token JWT

### 🏦 Contas
- Criação de contas vinculadas ao usuário

### 💸 Transações
- Depósito
- Saque
- Histórico de transações

---

## 🔐 Autenticação

Utiliza JWT:

```json
{
  "access_token": "TOKEN",
  "token_type": "bearer"
}
```

---

## 🧪 Testes

- Testes assíncronos com `pytest-asyncio`
- Banco isolado em memória
- Simulação completa da API com `httpx`

---

## ⚙️ Como rodar o projeto

### 1. Criar ambiente virtual

```bash
python -m venv venv
```

### 2. Ativar ambiente

```bash
# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Rodar API

```bash
uvicorn app.main:app --reload
```

Acesse:
👉 http://127.0.0.1:8000/docs

---

## 🧪 Rodar testes

```bash
python -m pytest
```

---

## 📊 Tecnologias Utilizadas

| Tecnologia | Uso |
|----------|-----|
| FastAPI | API Web |
| SQLAlchemy | ORM |
| SQLite | Banco de dados |
| Pytest | Testes |
| HTTPX | Cliente HTTP async |
| Passlib | Hash de senha |
| JWT | Autenticação |

---

## 🎯 Próximos Passos

- 🔐 Proteção de rotas com JWT
- 🏦 Transferência entre contas
- 📊 Extrato detalhado
- 🧱 Arquitetura em camadas (services/repositories)
- 🧪 Cobertura de testes completa

---

## 👨‍💻 Autor

Projeto desenvolvido para estudo de backend moderno com Python.

---

## ⭐ Considerações

Este projeto demonstra conceitos importantes de:

- Programação assíncrona
- APIs modernas
- Testes automatizados
- Boas práticas de backend

---

