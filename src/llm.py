import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

from src.config_loader import config

load_dotenv()

def get_llm():
    return ChatGroq(
        model=config["llm"]["model"],
        temperature=config["llm"]["temperature"],
        api_key=os.getenv("GROQ_API_KEY")
    )

llm = get_llm()