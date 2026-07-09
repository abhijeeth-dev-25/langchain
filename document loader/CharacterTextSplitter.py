# pyrefly: ignore [missing-import]
from langchain_community.document_loaders import TextLoader
# pyrefly: ignore [missing-import]
from langchain_text_splitters import CharacterTextSplitter

splitter = CharacterTextSplitter(
    separator = "",
    chunk_size = 10,
    chunk_overlap = 1
)

loader = TextLoader("document loader/real.txt")

doc = loader.load()

chunks = splitter.split_documents(doc)

for i in chunks:
    print(i.page_content)
    print()