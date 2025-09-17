from fastapi import FastAPI
import uvicorn
from queries_tabela import inserir_aluno, ler_alunos, ler_aluno_by_id, atualizar_aluno, deletar_aluno
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/listar_alunos")
def listar_alunos():
    alunos = ler_alunos()
    alunos_formatado = list()
    for aluno in alunos:
        alunos_formatado.append({ "id": aluno[0], "nome": aluno[1], "faixa": aluno[2], "idade": aluno[3], "plano": aluno[4]})
    return {"alunos": alunos_formatado}


@app.get("/listar_aluno/{aluno_id}")
def listar_aluno(aluno_id: int):
    aluno = ler_aluno_by_id(aluno_id)
    if not aluno:
        return JSONResponse(content={"message": "Nenhum aluno encontrado."}, status_code=404)    
    aluno_formatado = { "id": aluno[0], "nome": aluno[1], "faixa": aluno[2], "idade": aluno[3], "plano": aluno[4]}
    return JSONResponse(content=aluno_formatado, status_code=200)


@app.post("/adicionar_aluno")
def adicionar_aluno(nome: str, faixa: str, idade: int, plano: str):
    nome = nome.title()
    faixa = faixa.capitalize()
    plano = plano.capitalize()

    faixas_validas = ["Branca", "Azul", "Roxa", "Marrom", "Preta"]
    if faixa not in faixas_validas:
        return JSONResponse(content={"message": f"Faixa inválida. As faixas válidas são: {', '.join(faixas_validas)}."}, status_code=400)
    if idade < 4 or idade > 100:
        return JSONResponse(content={"message": "Idade inválida. A idade deve estar entre 4 e 100 anos."}, status_code=400)
    if plano not in ["Mensal", "Trimestral", "Anual", "Semestral", "Bolsa"]:
        return JSONResponse(content={"message": "Plano inválido. Os planos válidos são: Mensal, Trimestral, Anual, Semestral, Bolsa."}, status_code=400)
    inserir_aluno(nome, faixa, idade, plano)
    return {"mensagem": f"Aluno {nome} adicionado com sucesso!"}

@app.put("/atualizar_aluno/{aluno_id}")
def atualizar_aluno_endpoint(aluno_id: int, nome: str, faixa: str, idade: int, plano: str):
    nome = nome.title()
    faixa = faixa.capitalize()
    plano = plano.capitalize()

    faixas_validas = ["Branca", "Azul", "Roxa", "Marrom", "Preta"]
    if faixa not in faixas_validas:
        return JSONResponse(content={"message": f"Faixa inválida. As faixas válidas são: {', '.join(faixas_validas)}."}, status_code=400)
    if idade < 4 or idade > 100:
        return JSONResponse(content={"message": "Idade inválida. A idade deve estar entre 4 e 100 anos."}, status_code=400)
    if plano not in ["Mensal", "Trimestral", "Anual", "Semestral", "Bolsa"]:
        return JSONResponse(content={"message": "Plano inválido. Os planos válidos são: Mensal, Trimestral, Anual, Semestral, Bolsa."}, status_code=400)
    
    aluno_existente = ler_aluno_by_id(aluno_id)
    if not aluno_existente:
        return JSONResponse(content={"message": "Aluno não encontrado."}, status_code=404)

    atualizar_aluno(aluno_id, nome, faixa, idade, plano)
    return {"mensagem": f"Aluno {nome} atualizado com sucesso!"}


@app.delete("/deletar_aluno/{aluno_id}")
def deletar_aluno_endpoint(aluno_id: int):
    aluno_existente = ler_aluno_by_id(aluno_id)
    if not aluno_existente:
        return JSONResponse(content={"message": "Aluno não encontrado."}, status_code=404)

    deletar_aluno(aluno_id)
    return {"mensagem": f"Aluno {aluno_existente[1]} deletado com sucesso!"}    


if __name__ == "__main__":
    uvicorn.run(app='main:app', host="0.0.0.0", port=8000, reload=True)