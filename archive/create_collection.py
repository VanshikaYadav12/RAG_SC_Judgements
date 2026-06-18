from pymilvus import MilvusClient

client = MilvusClient(
    uri="http://localhost:19530"
)

if client.has_collection("legal_rag"):
    client.drop_collection("legal_rag")

print("Collection deleted")