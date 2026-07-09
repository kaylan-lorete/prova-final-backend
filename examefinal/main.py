from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Dict, Any

app = FastAPI()


db_produtos: List[Dict[str, Any]] = []


class Produto(BaseModel):
    nome: str
    preco: float = Field(..., gt=0, description="O preço deve ser maior que zero")
    em_estoque: bool = True



@app.get("/")
def read_root():
    return {"status": "ok"}

@app.get("/saudacao/{nome}")
def read_saudacao(nome: str):
    return {"mensagem": f"Olá, {nome}!"}


@app.post("/produtos")
def cadastrar_produto(produto: Produto):
    
    produto_dict = produto.model_dump()
    db_produtos.append(produto_dict)
    
    
    resposta = produto_dict.copy()
    resposta["mensagem"] = "Produto cadastrado com sucesso"
    return resposta

@app.get("/produtos")
def listar_produtos():
    return db_produtos

@app.get("/produtos/{indice}")
def obter_produto_por_indice(indice: int):
    
    if indice < 0 or indice >= len(db_produtos):
        raise HTTPException(
            status_code=404, 
            detail="Produto não encontrado no índice informado."
        )
    return db_produtos[indice]