from fastapi import FastAPI, HTTPException, Form
from llm_client import llmChat 
from pydantic import BaseModel

print("back code will go there. lets write our first api")
app = FastAPI()

class MovieRequest(BaseModel):
    query: str

@app.get("/basic")
def getBasic():
    return """Movie Agent started! 🚀
Using model : qwen2.5:7b-instruct
Ollama host : http://localhost:11434"""



# Async POST endpoint
@app.post("/movie")
async def askMovieAgent(request: MovieRequest):  # ✅ Pydantic model
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    response = await llmChat(request.query)  # ✅ directly call llmChat

    return {
        "query": request.query,
        "response": response
    }



# Separate async helper function
async def process_query(query: str, model: str) -> str:
    # Replace this with your actual Ollama call
    # e.g., await ollama_client.chat(...)
    response = await llmChat(query)
    return f"Processing '{query}' using {model} and resut is {response}"

# @app.post("/chat")
# async def chat(
#     query: str = Form(...)
# ):
#     if not query.strip():
#         raise HTTPException(status_code=400, detail="Query cannot be empty")

#     result = await chat_agent.run(query)

#     return {
#         "answer": result
#     }