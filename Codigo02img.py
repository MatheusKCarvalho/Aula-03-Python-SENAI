import cv2
from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.media import Image
from agno.models.openai import OpenResponses, OpenAIResponses
from pathlib import Path

from sqlalchemy import false

objetos1 = ["Garrafa de água", "Garrafa"]

def recomendacoes(objeto:str):
    ok = False
    for obj in range(len(objeto)):
        if objetos1[obj] == objeto:
            ok = True
    if ok:
        return "Beba mais água"
    return "não tenho recomandações p/ este objeto"

#API
API = "" #coloque sua api aqui

#Captura da imagem da webcam do pc

webcam = cv2.VideoCapture(0)
if webcam.isOpened():
    validacao, frame = webcam.read()
    while validacao:
        validacao, frame = webcam.read()
        imagemCamera = cv2.flip(frame, 1)
        frameComRetangulo = cv2.rectangle(frame, (440,70), (250,400), (0,0,155), 2)
        cv2.imshow("video da web cam", frame)
        chave = cv2.waitKey(5)
        if chave == 27: #ESC
            break
    cv2.imwrite("imagem.png", frame)
webcam.release()
cv2.destroyAllWindows()

caminhoImagem = Path("imagem.png")

agenteWebcam = Agent (
    model = OpenAIResponses(
        id = "gpt-5.2",
        api_key = API,
    ),
    markdown= True,
    learning= True,

    #Adicionando memoria

    db= SqliteDb(db_file="agenteImg.db"),
    add_history_to_context= True,
    num_history_runs= 5,
    tools=[recomendacoes],
    instructions="voce é um agente que reconhece apenas oque está dentro do quadrado vermelho escuro!" #mude as instrucoes se ele nao tiver funcionando como desejado
                 "nao falar sobre oque está fora do quadrado o vermelho escuro, ignore oq está fora do quadrado vermelho escuro"
                 "se tiver uma garrafa de agua detro fale garrafa e apos isso fale as recomendacoes da tools"
)

byte = caminhoImagem.read_bytes()
agenteWebcam.print_response(
    "me fale sobre está imagem",
    images=[Image(content=byte)],
        )

while True:
    pergunta = input("\nDigite sua pergunta ou sair")
    if pergunta.lower() == "sair":
        print("Saindo do programa")
        break
    agenteWebcam.print_response(
        pergunta,
        images=[Image(content=byte)],
    )