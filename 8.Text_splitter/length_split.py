from langchain_text_splitters import CharacterTextSplitter

text= """Beneath the sky, beneath the sun,
A game begins, the battle's on. 
The bat swings high, the ball takes flight,
Eleven hearts burn with delight."""

spliter = CharacterTextSplitter(
    chunk_size= 30,
    chunk_overlap=0,
    separator=''
)

result = spliter.split_text(text)

print(len(result))

print(type(result))

print(result)