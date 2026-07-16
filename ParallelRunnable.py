# pyrefly: ignore [missing-import]
from dotenv import load_dotenv

load_dotenv()

# pyrefly: ignore [missing-import]
from langchain_core.prompts import ChatPromptTemplate
# pyrefly: ignore [missing-import]
from langchain_core.output_parsers import StrOutputParser
# pyrefly: ignore [missing-import]
from langchain.chat_models import init_chat_model
# pyrefly: ignore [missing-import]
from langchain_core.runnables import RunnableParallel, RunnableLambda


model = init_chat_model("mistral-small-latest")
parser = StrOutputParser()

short_prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in 1-2 lines"
)

detail_prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in detail"
)
 
chain = RunnableParallel({
    "short": RunnableLambda(lambda x : x ["short"]) | short_prompt | model | parser,
    "detail": RunnableLambda(lambda x : x ["detail"]) | detail_prompt | model | parser
})


result = chain.invoke({
    "short" : {"topic": "Machine Learning"},
    "detail" : {"topic": "Deep Learning"}
})

print(result['short'])
print(result['detail'])