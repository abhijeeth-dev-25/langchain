# pyrefly: ignore [missing-import]
from langchain_community.document_loaders import PyPDFLoader

data = PyPDFLoader("document loader/muna.pdf")

docs = data.load()

print(docs[3])