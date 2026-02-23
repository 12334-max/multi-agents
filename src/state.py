
from typing import Annotated, Sequence, TypedDict

from langchain_classic.schema import BaseMessage
from langgraph.graph import add_messages



class AgenteState(TypedDict):
    # add_messages: agrega un nuevo mensage en la lista
    messages: Annotated[Sequence[BaseMessage], add_messages]