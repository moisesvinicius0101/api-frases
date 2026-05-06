# 📜 API de Frases (Quotes API)

Uma API simples e eficiente desenvolvida com **FastAPI** para gerir e consultar frases inspiradoras ou citações, organizada por categorias.

## 🚀 Tecnologias Utilizadas
* [Python](https://www.python.org/)
* [FastAPI](https://fastapi.tiangolo.com/) (Framework web moderno e rápido)
* [Uvicorn](https://www.uvicorn.org/) (Servidor ASGI)

## 🛠️ Como Executar o Projeto Localmente

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/moisesvinicius0101/api-frases.git
    cd api-frases
    ```

2.  **Crie um ambiente virtual:**
    ```bash
    python -m venv venv
    ```

3.  **Ative o ambiente virtual:**
    * Windows: `venv\Scripts\activate`
    * Linux/Mac: `source venv/bin/activate`

4.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```
    *(Caso não tenha o arquivo, instale manualmente: `pip install fastapi uvicorn`)*

5.  **Inicie o servidor:**
    ```bash
    uvicorn main:app --reload
    ```
    A API estará disponível em: `http://127.0.0.1:8000`

## 📖 Documentação (Endpoints)

A documentação interativa da API pode ser acedida em `/docs` (Swagger UI).

### Endpoints de Frases (`Quotes`):

| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| **GET** | `/quotes/random` | Retorna uma frase aleatória. |
| **GET** | `/quotes/` | Lista todas as frases registadas. |
| **POST** | `/quotes/` | Cria uma nova frase no sistema. |
| **GET** | `/quotes/{category}` | Lista frases filtradas por uma categoria específica. |
| **PUT** | `/quotes/{quote_id}` | Atualiza os dados de uma frase existente pelo ID. |
| **DELETE** | `/quotes/{quote_id}` | Remove uma frase do sistema pelo ID. |

[img]()
├── requirements.txt # Lista de dependências
├── .gitignore       # Arquivos ignorados pelo Git (venv, etc)
└── README.md        # Documentação do projeto
