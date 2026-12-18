from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from pymongo import MongoClient

api_key = ""


loader = TextLoader("example.txt")
document = loader.load()



text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)

docs = text_splitter.split_documents(document)
print(docs)
embeddings = OpenAIEmbeddings(api_key = api_key)


Client = MongoClient("")


db = Client["LDRPag"]
collection = db["textDoc"]

for doc in docs:
    embedding = embeddings.embed_query(doc.page_content)
    document_data = {
        "text": doc.page_content,
        "embedding": embedding
    }
    collection.insert_one(document_data)

print("Documents ingested and stored in MongoDB.")
