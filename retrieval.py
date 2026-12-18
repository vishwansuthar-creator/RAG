from langchain_openai import ChatOpenAI, OpenAIEmbeddings  
from pymongo import MongoClient
from langchain_mongodb import MongoDBAtlasVectorSearch

client =  MongoClient("mongodb+srv://vaidehi26:vaidehi2611@cluster-1.gduafj5.mongodb.net/?appName=Cluster0")

api_key = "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"

db = client["LDRPag"]
collection = db["textDoc"]
embedding = OpenAIEmbeddings(api_key=api_key)
vector_store = MongoDBAtlasVectorSearch(
    collection=collection,
    embedding=embedding,
    index_name="ldrp_index"
)
query = "Jack is in which jungle?"

ans = vector_store.similarity_search(query=query, k=3)
print(ans)
context = "".join([doc.page_content for doc in ans])

print("Context:", context)

prompt = f"""answer based on following context only.
if answer is not found in context, say "I don't know".
Context: {context}
Question: {query}
"""

llm = ChatOpenAI(model="gpt-4.1-mini",api_key=api_key)
response = llm.invoke(prompt)
print("Answer:", response.content)