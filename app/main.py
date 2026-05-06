
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware 
from app.routes import quotes

app = FastAPI(title="Minha API de Frases")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # link of the frontend application, e.g., "http://localhost:3000" or "https://myfrontend.com"
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(quotes.router)


@app.get("/")
async def root():
    return {"message": "API Online! Acesse /docs para ver a documentação."}