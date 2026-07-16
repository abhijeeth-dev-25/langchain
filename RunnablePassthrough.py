from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough , RunnableParallel

load_dotenv()

model = init_chat_model("mistral-small-latest")

parser = StrOutputParser()


code_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that writes code."),
    ("user", "Write a code for {language} that will {task}")
])

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an helpful assistant, who explain the code in simple tearm, line by line."),
    ("user", "Explain the code in simple words:\n{code}")
])

seq = code_prompt | model | parser

seq2 = RunnableParallel(
    {"code": RunnablePassthrough(),
    "explanation": explain_prompt | model | parser
    }
)

chain = seq | seq2

result = chain.invoke({"language":"python", "task":"print sum of first n natural numbers"})


print(result['code'])
print(result['explanation'])