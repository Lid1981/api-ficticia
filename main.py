from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Minha API de IA Econômica")

# Modelo do que a API espera receber
class Pedido(BaseModel):
    prompt: str
    temperatura: float = 0.5
    max_tokens: int = 100

@app.post("/gerar")
async def gerar_resposta(corpo: Pedido):
    # Simulação de resposta correta e econômica
    return {
        "resposta": f"IA diz: Recebi seu prompt '{corpo.prompt}'",
        "tokens_poupados": 500 - corpo.max_tokens,
        "clima_servidor": "Frio e Eficiente ❄️"
    }

@app.get("/")
def inicio():
    return {"mensagem": "API Online! Vá para /docs para testar."}
