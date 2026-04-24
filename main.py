from fastapi import FastAPI
from pydantic import BaseModel
import os 

os.environ["MISTRAL_API_KEY"] = "you api key"

from langchain_mistralai import ChatMistralAI
from fastapi.middleware.cors import CORSMiddleware
app =FastAPI()

llm = ChatMistralAI(model="mistral-small-2506")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # sab allow (dev ke liye)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class InterviewRequest(BaseModel):
    role:str
    answer:str = ""

@app.post("/interview")
def  interview(data: InterviewRequest):
    if data.answer == "":
        prompt = f"Ask one question for {data.role}"
    else:
       prompt = f"""
You are a professional interviewer.

Ask smart follow-up questions based on user answer.

If answer is given:
- Give feedback
- Give score (out of 10)
- Ask next question

Role: {data.role}
Answer: {data.answer}

"""
        
    response = llm.invoke(prompt)
    return {"result": response.content}