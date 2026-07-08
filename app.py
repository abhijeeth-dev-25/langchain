# pyrefly: ignore [missing-import]
from dotenv import load_dotenv
# pyrefly: ignore [missing-import]
from langchain.chat_models import init_chat_model
# pyrefly: ignore [missing-import]
from langchain_community.document_loaders import PyPDFLoader
# pyrefly: ignore [missing-import]
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

loader = PyPDFLoader("document loader/muna.pdf")
docs = loader.load()

template = ChatPromptTemplate.from_messages(
    [
        ("system", "you are a AI that summarizes the text"),
        ("human", "{data}")
    ]
)

model = init_chat_model("mistral-medium-3-5")

prompt = template.format_messages(data = docs[0].page_content)

response = model.invoke(prompt)

print(response.content)