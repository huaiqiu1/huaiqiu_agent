from fastapi import FastAPI
from pydantic import BaseModel
from agent import agent_pipeline

app = FastAPI()

class Req(BaseModel):
    message:str
    session_id:str

@app.post("/chat")
def chat(r:Req):
    return agent_pipeline(r.message, r.session_id)