from dotenv import load_dotenv
load_dotenv()

from langchain_community.tools import TavilySearchResults
from langchain_core.output_parsers import StrOutputParser
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate

tool = TavilySearchResults(
    max_results = 3
)       

parser = StrOutputParser()

model = init_chat_model("mistral-small-latest")

prompt = ChatPromptTemplate.from_template(
    """
    You are a helpful AI assistant.
    Summarize the following news into clear bullet points.
    {news}
    """
)

chain = tool | prompt | model | parser

result = chain.invoke("latest news about AI in 2026")

print(result)