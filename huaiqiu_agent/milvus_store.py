from pymilvus import connections, Collection, FieldSchema, CollectionSchema, DataType

connections.connect("default", host="localhost", port="19530")

fields = [
    FieldSchema(name="id", dtype=DataType.INT64, is_primary=True, auto_id=True),
    FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=1536),
    FieldSchema(name="text", dtype=DataType.VARCHAR, max_length=500)
]

schema = CollectionSchema(fields)
collection = Collection("docs", schema)

def insert_data(embeddings, texts):
    collection.insert([embeddings, texts])
    collection.flush()

def search(embedding, k=3):
    collection.load()
    results = collection.search([embedding], "embedding", {"metric_type":"L2"}, limit=k)
    return [hit.entity.get("text") for hit in results[0]]