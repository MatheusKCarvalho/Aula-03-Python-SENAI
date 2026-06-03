from agno.agent import Agent #Importa a classe agente do modulo agno
from agno.media import Image
from agno.models.openai import OpenResponses, OpenAIResponses
from pathlib import Path

#Defina Sua Key API Da OpenAI Aqui
API = "" #coloque sua API aqui

#qual caminho que está a imagem
imagem_caminho = Path("amostra.jpg")

#Configuração do agente

agenteVisao = Agent(
    model=OpenAIResponses(
        id = "gpt-4o",
    api_key = API,),
    markdown=True
)

#Converter a imagem em Bytes

imagemEmBytes = imagem_caminho.read_bytes()

agenteVisao.print_response(
    "Me fale sobre está imagem",
    images=[Image(content=imagemEmBytes)]
)