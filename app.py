import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pymongo import MongoClient
from datetime import datetime, UTC
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")
mongo_url = os.getenv("MONGODB_URL")

client = MongoClient(mongo_url)
db = client["StudyBot"]
collection = db["users"]

app = FastAPI()

class ChatRequest(BaseModel):
    user_id:str
    question:str

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials = True
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "you are a study bot, tell me the ans with respact to the study"),
        ("placeholder", "{history}"),
        ("user","{question}")
    ]
)


llm = ChatGroq(api_key = groq_api_key, model = "openai/gpt-oss-20b") 
chain = prompt | llm

user_id = "user07"

def get_history(user_id):
    chats = collection.find({"user_id": user_id}).sort("timestamp", 1)
    history = []

    for chat in chats:
        history.append((chat["role"], chat["message"]))
    return history

@app.get("/")
def home():
    return {"message": "Welcome to the Study Specialist Chatbot API!"}


@app.post("/StudyBot")
def chat(request: ChatRequest):
    history = get_history(request.user_id)
    response = chain.invoke({"history":history,  "question":request.question})

    collection.insert_one({
    "user_id": request.user_id,
    "role": "user",
    "message": request.question,
    "timestamp": datetime.now(UTC)
    })

    collection.insert_one({
    "user_id": request.user_id,
    "role": "assistant",
    "message": response.content,
    "timestamp": datetime.now(UTC)
    })

    return {"response" : response.content}
                

