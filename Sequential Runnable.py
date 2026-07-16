# pyrefly: ignore [missing-import]
from dotenv import load_dotenv

load_dotenv()

# pyrefly: ignore [missing-import]
from langchain_core.prompts import ChatPromptTemplate
# pyrefly: ignore [missing-import]
from langchain_core.output_parsers import StrOutputParser
# pyrefly: ignore [missing-import]
from langchain.chat_models import init_chat_model


model = init_chat_model("mistral-small-latest")
parser = StrOutputParser()

prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in detail"
)

chain = prompt | model | parser


result = chain.invoke({"topic": "Deep Learning"})

print(result)