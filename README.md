# 📡 Monitor Check API

![Python](https://img.shields.io/badge/python-3.12%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/flask-%23000.svg?style=for-the-badge&logo=flask&logoColor=white)
![UV](https://img.shields.io/badge/uv-%23483285.svg?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHBhdGggZD0iTTEzLjM0OTUgMy4xODk0OEwxMi4wMDAxIDguMzQzNDhMMTAuNjUwNiAzLjE4OTQ4QzEwLjM5ODIgMi40ODU4MyAxMS4yMjYyIDEuOTk5OTkgMTEuODQzNiAyLjMzMTQ4TDEyLjAwMDEgMi41Njg0OEwxMi4xNTY2IDIuMzMxNDhDMTIuNzczOSAxLjk5OTk5IDEzLjYwMiAyLjQ4NTgzIDEzLjM0OTUgMy4xODk0OFoiIGZpbGw9IiNCNkE4RkYiLz4KPHBhdGggZD0iTTE5LjA3MTEgNS42MzYwNEwxNi40OTQxIDguMjEzMDNMMTMuOTI4OSA1LjY0Nzg4QzEzLjQ2NSA1LjE4Mjk4IDEyLjcxMzEgNS41Mjg0MyAxMi43MTA2IDYuMjM3ODhMMTIuNzEwMyA4LjM0MzQ4TDEyLjAwMDEgOC4zNDM0OEwxMS4yODk3IDguMzQzNDhMMTEuMjg5NCA2LjIzNzg4QzExLjI4NjkgNS41Mjg0MyAxMC41MzUgNS4xODI5OCAxMC4wNzExIDUuNjQ3ODhMNy41MDU5MSA4LjIxMzAzTDUuMDY0NDUgNS40OTk5OEM0LjU2MTEzIDUuMDAzNDggNC4xMTI0MyA1Ljg0NjQ4IDQuNTk2NDUgNi4zMzA0OEwxMS4yODk3IDEzLjAyOTZDMTEuNjgwOSAxMy40MjA4IDEyLjMxOTMgMTMuNDIwOCAxMi43MTA2IDEzLjAyOTZMMTkuNDAzNiA2LjQ2NjQ4QzE5Ljg4NzYgNS45ODI0OCAxOS41NzQ0IDUuMTM5NDggMTkuMDcxMSA1LjYzNjA0WiIgZmlsbD0iI0I2QThGRiIvPgo8cGF0aCBkPSJNNy41MDU5MSA4LjIxMzAzTDEwLjA3MTEgNS42NDc4OEMxMC41MzUgNS4xODI5OCAxMS4yODY5IDUuNTI4NDMgMTEuMjg5NCA2LjIzNzg4TDExLjI4OTcgOC4zNDM0OEwxMi4wMDAxIDguMzQzNDhMMTIuNzEwMyA4LjM0MzQ4TDEyLjcxMDYgNi4yMzc4OEMxMi43MTMxIDUuNTI4NDMgMTMuNDY1IDUuMTgyOTggMTMuOTI4OSA1LjY0Nzg4TDE2LjQ5NDEgOC4yMTMwM0wxOS4wNzExIDUuNjM2MDRDMTkuNTc0NCA1LjEzOTQ4IDE5Ljg4NzYgNS45ODI0OCAxOS40MDM2IDYuNDY2NDhMMTIuNzEwNiAxMy4wMjk2QzEyLjMxOTMgMTMuNDIwOCAxMS42ODA5IDEzLjQyMDggMTEuMjg5NyAxMy4wMjk2TDQuNTk2NDUgNi4zMzA0OEM0LjExMjQzIDUuODQ2NDggNC41NjExMyA1" />

API RESTful simples, desenvolvida com Flask, para verificar a conectividade de rede com hosts e portas específicas.

---

## 📋 Índice

- [✨ Funcionalidades](#-funcionalidades)
- [🚀 Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [🔧 Pré-requisitos](#-pré-requisitos)
- [🏁 Como Começar](#-como-começar)
- [📡 Endpoints da API](#-endpoints-da-api)
- [🚢 Implantação (Deploy)](#-implantação-deploy)

---

## ✨ Funcionalidades

- ✅ Verificação de conectividade para um único host e porta.
- ✅ Verificação de conectividade para um host e múltiplas portas em uma única requisição.
- ✅ Respostas rápidas em formato JSON, indicando o status da conexão.

---

## 🚀 Tecnologias Utilizadas

- **Backend**:
  - Python 3.12+
  - Flask
- **Gerenciador de Pacotes**:
  - [uv](https://github.com/astral-sh/uv) (Um instalador e resolvedor de pacotes Python extremamente rápido)

---

## 🔧 Pré-requisitos

Antes de começar, você precisará ter instalado em sua máquina:
*   [Python 3.12 ou superior](https://www.python.org/downloads/).
*   [uv](https://github.com/astral-sh/uv#installation).

---

## 🏁 Como Começar

Siga os passos abaixo para executar o projeto localmente:

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/seu-usuario/monitor-check-uv.git
    cd monitor-check-uv
    ```

2.  **Crie um ambiente virtual e instale as dependências com `uv`:**
    ```bash
    # Este comando cria um .venv e instala os pacotes do uv.lock
    uv sync
    ```

3.  **Execute a aplicação Flask:**
    ```bash
    # Use o 'uv run' para executar o comando dentro do ambiente virtual
    uv run flask --app main run --host=0.0.0.0
    ```

4.  A API estará disponível em `http://localhost:5000`.

---

## 📡 Endpoints da API

### Verificação de Porta Única

Verifica a conectividade para um único host e porta.

`GET /check/<host>/<port>`

**Exemplo de uso com `curl`:**
```bash
curl http://localhost:5000/check/google.com/80
```

**Exemplo de Resposta (Sucesso):**
```json
{
  "host": "google.com",
  "message": "Conexão bem-sucedida.",
  "port": 80,
  "status": "sucesso"
}
```

### Verificação de Múltiplas Portas

Verifica a conectividade para um host em duas portas diferentes.

`GET /check/<host>/<port1>/<port2>`

**Exemplo de uso com `curl`:**
```bash
curl http://localhost:5000/check/google.com/80/443
```

**Exemplo de Resposta (Sucesso):**
```json
[
  {
    "host": "google.com",
    "id": 1,
    "message": "Conexão bem-sucedida.",
    "port": 80,
    "status": "sucesso"
  },
  {
    "host": "google.com",
    "id": 2,
    "message": "Conexão bem-sucedida.",
    "port": 443,
    "status": "sucesso"
  }
]
```

---

## 🚢Boas Prática de Implantação (Deploy)

Para um ambiente de produção, não é recomendado usar o servidor de desenvolvimento do Flask. Em vez disso, use um servidor WSGI como o Gunicorn.

1.  **Adicione o Gunicorn às dependências:**
    ```bash
    uv pip install gunicorn
    ```

2.  **Execute a aplicação com Gunicorn:**
    ```bash
    uv run gunicorn --workers 4 --bind 0.0.0.0:5000 main:app
    ```

Obs.: A aplicação mencionada não utiliza gunicorn pois as consultas são para endereços locais, não havendo a necessidade de maior desempenho.