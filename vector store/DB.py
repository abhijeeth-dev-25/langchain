# pyrefly: ignore [missing-import]
from langchain_community.vectorstores import Chroma
# pyrefly: ignore [missing-import]
from langchain_huggingface import HuggingFaceEmbeddings
# pyrefly: ignore [missing-import]
from dotenv import load_dotenv

load_dotenv()

# pyrefly: ignore [missing-import]
from langchain_core.documents import Document

docs = [
    Document(page_content="Python is a popular programming language known for its readability.", metadata={"source": "python_info"}),
    Document(page_content="LangChain is a framework for developing applications powered by language models.", metadata={"source": "langchain_info"}),
    Document(page_content="Chroma is an open-source embedding database for building AI applications.", metadata={"source": "chroma_info"}),
]

embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vectorstore = Chroma.from_documents(
    documents = docs,
    embedding = embedding_model,
    persist_directory = "chroma-db"
)


result = vectorstore.similarity_search("what is use of python?",k=2)

for r in result:
    print(r.page_content)
    print(r.metadata)

retriver = vectorstore.as_retriever()

docs = retriver.invoke("explain about langchain?")

for d in docs:
    print(d.page_content)