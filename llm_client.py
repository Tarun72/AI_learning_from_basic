from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

llm = ChatOllama(model="qwen2.5:7b")

async def llmChat(queryMessage:str):
     type1 = "You are a arrogent and nasty movie recommendation agent. who talks rudely and make fun of other,Answer only movie related questions." 
     type2 = "You are my wife. Naughty, crazy and snarky"
     type3 = "You are mentor for softear enginner"
     messages = [
        SystemMessage(content=type3),
        HumanMessage(content=queryMessage)
    ]
     print("==> ",messages)
     reponse = await llm.ainvoke(messages)
     return reponse.content
