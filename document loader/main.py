# pyrefly: ignore [missing-import]
from langchain_community.document_loaders import TextLoader

loader = TextLoader("document loader/notes.txt")

doc = loader.load()


print(doc[0].page_content)