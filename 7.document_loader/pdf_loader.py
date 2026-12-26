from langchain_community.document_loaders import PyPDFLoader  # when there is more text data then we use pypdf loader 

loader = PyPDFLoader('Math_sheet.pdf')

docs= loader.load()

print(len(docs))

print(docs[0].page_content)