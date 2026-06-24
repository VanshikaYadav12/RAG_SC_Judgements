from pymilvus import (
    MilvusClient,
    DataType,
    Function,
    FunctionType
)

COLLECTION_NAME = "legal_bare_acts"

client = MilvusClient(
    uri="http://localhost:19530"
)

schema = client.create_schema(
    auto_id=True,
    enable_dynamic_field=False
)

# Primary Key
schema.add_field(
    field_name="id",
    datatype=DataType.INT64,
    is_primary=True
)

# Metadata
schema.add_field(
    field_name="act_name",
    datatype=DataType.VARCHAR,
    max_length=1000
)

schema.add_field(
    field_name="chapter",
    datatype=DataType.VARCHAR,
    max_length=500
)

schema.add_field(
    field_name="section_number",
    datatype=DataType.VARCHAR,
    max_length=100
)

schema.add_field(
    field_name="section_title",
    datatype=DataType.VARCHAR,
    max_length=2000
)

schema.add_field(
    field_name="url",
    datatype=DataType.VARCHAR,
    max_length=1000
)

schema.add_field(
    field_name="text",
    datatype=DataType.VARCHAR,
    max_length=65535,
    enable_analyzer=True,
    enable_match=True
)

# Dense Embedding
schema.add_field(
    field_name="dense",
    datatype=DataType.FLOAT_VECTOR,
    dim=768
)

# Sparse BM25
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

if client.has_collection(
    COLLECTION_NAME
):
    client.drop_collection(
        COLLECTION_NAME
    )

client.create_collection(
    collection_name=COLLECTION_NAME,
    schema=schema
)

print(
    f"{COLLECTION_NAME} created successfully."
)