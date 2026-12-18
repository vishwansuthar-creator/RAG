from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from pymongo import MongoClient

api_key = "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"

loader = TextLoader("example.txt")
document = loader.load()



text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)

docs = text_splitter.split_documents(document)
print(docs)
embeddings = OpenAIEmbeddings(api_key = api_key)


Client = MongoClient("mongodb+srv://vishwa21:vishwa2111@cluster0.jciotph.mongodb.net/")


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