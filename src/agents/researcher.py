

# Herramineta para el agente investigador
from json import tool

from langchain_openai import ChatOpenAI

from src.state import AgenteState

@tool
def search_web(query: str):
    """Busca informacion en internet sobre un tema"""
    return f"Resultado de busqueda: {query}"

# Configuracion del LLM
llm = ChatOpenAI(model="gpt-4o", api_key="mi_api_key")

# Agregando las herramientas para el agente investigador
agente_investigador = llm.bind_tools([search_web])

def researcher_node(state: AgenteState):
    message= state['messages']
    response = agente_investigador.invoke(message)
    return {"messages": [response]}