
# pyrefly: ignore [missing-import]
from dotenv import load_dotenv
# pyrefly: ignore [missing-import]
from langchain.chat_models import init_chat_model
# pyrefly: ignore [missing-import]
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

template = ChatPromptTemplate.from_messages(
    [
        ("system", "you are a AI that summarizes the text"),
        ("human", "{data}")
    ]
)

model = init_chat_model("mistral-medium-3-5")
