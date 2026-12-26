from langchain_text_splitters import RecursiveCharacterTextSplitter

text= """Beneath the sky, beneath the sun,
A game begins, the battle's on. 
The bat swings high, the ball takes flight,
Eleven hearts burn with delight."""

spliter = RecursiveCharacterTextSplitter(
    chunk_size= 40,
    chunk_overlap=0,
)

chunk = spliter.split_text(text) 

print(len(chunk))
print(chunk)