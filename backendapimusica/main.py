from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Musica(BaseModel):
    id: Optional[int] = None
    titulo: str
    artista: str
    album: str
    ano: int

db_musicas = [
    Musica(id=1, titulo="Numb", artista="Linkin Park", album="Meteora", ano=2003),
    Musica(id=2, titulo="Everlong", artista="Foo Fighters", album="The Colour and the Shape", ano=1997),
    Musica(id=3, titulo="Yellow", artista="Coldplay", album="Parachutes", ano=2000),
    Musica(id=4, titulo="Smells Like Teen Spirit", artista="Nirvana", album="Nevermind", ano=1991),
    Musica(id=5, titulo="Californication", artista="Red Hot Chili Peppers", album="Californication", ano=1999),
]
contador_id = 6

@app.get("/musicas", response_model=List[Musica])
def listar_musicas():
    return db_musicas

@app.get("/musicas/{id}", response_model=Musica)
def buscar_musica(id: int):
    for m in db_musicas:
        if m.id == id:
            return m
    raise HTTPException(status_code=404, detail="Música não encontrada")

@app.post("/musicas", response_model=Musica, status_code=status.HTTP_201_CREATED)
def cadastrar_musica(musica: Musica):
    global contador_id
    musica.id = contador_id
    db_musicas.append(musica)
    contador_id += 1
    return musica

@app.put("/musicas/{id}", response_model=Musica)
def atualizar_musica(id: int, musica_atualizada: Musica):
    for index, m in enumerate(db_musicas):
        if m.id == id:
            musica_atualizada.id = id
            db_musicas[index] = musica_atualizada
            return musica_atualizada
    raise HTTPException(status_code=404, detail="Música não encontrada")

@app.delete("/musicas/{id}", status_code=status.HTTP_204_NO_CONTENT)
def excluir_musica(id: int):
    for index, m in enumerate(db_musicas):
        if m.id == id:
            del db_musicas[index]
            return
    raise HTTPException(status_code=404, detail="Música não encontrada")