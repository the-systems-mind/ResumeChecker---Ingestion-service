import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)

job_collection = client.get_or_create_collection( #1
    name="job_collection"
)

print(
    "Job Collection Count:",
    job_collection.count()
)