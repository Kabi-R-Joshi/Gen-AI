from langchain_community.document_loaders import WebBaseLoader

url = "https://www.flipkart.com/yonex-astrox-100-zz-multicolor-strung-badminton-racquet/p/itm26cd1819a56d4"

loader= WebBaseLoader(url)

docs= loader.load()

print(len(docs))

print(docs[0].page_content)