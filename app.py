
# pyrefly: ignore [missing-import]
from create_database import vectorstore
# pyrefly: ignore [missing-import]
from dotenv import load_dotenv
# pyrefly: ignore [missing-import]
from langchain.chat_models import init_chat_model
# pyrefly: ignore [missing-import]
from langchain_core.prompts import ChatPromptTemplate
# pyrefly: ignore [missing-import]
from langchain_community.vectorstores import Chroma
# pyrefly: ignore [missing-import]
from langchain_huggingface import HuggingFaceEmbeddings


load_dotenv()

embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vectorstore = Chroma(
    persist_directory = "chroma-db",
    embedding_function = embedding_model
)


retriever = vectorstore.as_retriever(
    search_type = "mmr",
    search_kwargs = {
        "k" : 4,
        "fetch_k" : 10,
        "lambda_mult" : 0.5
    }
)

llm = init_chat_model("mistral-small-latest")

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a helpful AI assistant.
        Use ONLY the provided context to answer the question.
        
        if the answer is not present in the context,
        say: "I could not find the answer in the document."
        """
    ),(
        "human",
        """ context: {context}
        Question: {question} """
    )
])

print("------ welcome -------")
print("enter '0' to exit from the chat!")

while True:
    query = input(" You : ")

    if query == "0" :
        break

    docs = retriever.invoke(query)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    final_prompt = prompt.invoke({
        "context" : context,
        "question" : query
    })

    response = llm.invoke(final_prompt)

    print(f"\n AI : { response.content }")
    print()
 