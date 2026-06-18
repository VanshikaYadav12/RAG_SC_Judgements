from pymilvus import connections, Collection

connections.connect(
    host="localhost",
    port="19530"
)

collection = Collection("legal_rag")

collection.load()

print("Entities:", collection.num_entities)