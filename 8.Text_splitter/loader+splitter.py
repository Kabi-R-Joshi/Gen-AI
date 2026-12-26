from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('Math_sheet.pdf')

docs= loader.load()

spliter = CharacterTextSplitter(
    chunk_size= 100,
    chunk_overlap=0,
    separator=''
)

result = spliter.split_documents(docs)  # split document is used for loading the documents

print(len(result))

print(type(result))

print(result)