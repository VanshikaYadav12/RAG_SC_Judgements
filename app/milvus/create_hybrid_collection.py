from pymilvus import (
    MilvusClient,
    DataType,
    Function,
    FunctionType
)

client = MilvusClient(
    uri="http://localhost:19530"
)

schema = client.create_schema(
    auto_id=True,
    enable_dynamic_field=False
)

schema.add_field(
    field_name="id",
    datatype=DataType.INT64,
    is_primary=True
)

schema.add_field(
    field_name="doc_id",
    datatype=DataType.VARCHAR,
    max_length=100
)

schema.add_field(
    field_name="chunk_id",
    datatype=DataType.VARCHAR,
    max_length=100
)

schema.add_field(
    field_name="court",
    datatype=DataType.VARCHAR,
    max_length=500
)

schema.add_field(
    field_name="title",
    datatype=DataType.VARCHAR,
    max_length=2000
)

schema.add_field(
    field_name="judgment_date",
    datatype=DataType.VARCHAR,
    max_length=100
)

schema.add_field(
    field_name="year",
    datatype=DataType.INT64
)

schema.add_field(
    field_name="month",
    datatype=DataType.INT64
)

schema.add_field(
    field_name="author",
    datatype=DataType.VARCHAR,
    max_length=500
)

schema.add_field(
    field_name="bench",
    datatype=DataType.VARCHAR,
    max_length=500
)

schema.add_field(
    field_name="petitioner",
    datatype=DataType.VARCHAR,
    max_length=1000
)

schema.add_field(
    field_name="respondent",
    datatype=DataType.VARCHAR,
    max_length=1000
)

schema.add_field(
    field_name="url",
    datatype=DataType.VARCHAR,
    max_length=500
)

schema.add_field(
    field_name="citations_count",
    datatype=DataType.INT64
)

schema.add_field(
    field_name="text",
    datatype=DataType.VARCHAR,
    max_length=65535,
    enable_analyzer=True,
    enable_match=True
)

# Dense Vector
schema.add_field(
    field_name="dense",
    datatype=DataType.FLOAT_VECTOR,
    dim=768
)

# BM25 Output Field
schema.add_field(
    field_name="sparse",
    datatype=DataType.SPARSE_FLOAT_VECTOR
)

bm25_function = Function(
    name="text_bm25_emb",
    function_type=FunctionType.BM25,
    input_field_names=["text"],
    output_field_names=["sparse"]
)

schema.add_function(
    bm25_function
)
if client.has_collection("legal_rag"):
    client.drop_collection("legal_rag")

client.create_collection(
    collection_name="legal_rag",
    schema=schema
)

print("Hybrid Collection Created")