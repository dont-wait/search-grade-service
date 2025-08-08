from config import qdrant_client, qdrant_collection
from qdrant_client.http import models as rest

# services/vector_service.py
from config import qdrant_client, qdrant_collection
from qdrant_client.models import Distance, VectorParams, PointStruct


def create_collection_if_not_exists():
    collections = qdrant_client.get_collections().collections
    if not any(c.name == qdrant_collection for c in collections):
        qdrant_client.recreate_collection(
            collection_name=qdrant_collection,
            vectors_config=VectorParams(size=768, distance=Distance.COSINE)
        )
        print(f"✅ Created collection: {qdrant_collection}")
    else:
        print(f"⚠️ Collection '{qdrant_collection}' already exists.")


def upsert_student(student_id, name, math, literature, role_access, vector):
    qdrant_client.upsert(
        collection_name=qdrant_collection,
        points=[
            PointStruct(
                id=int(student_id),  # ✅ ép về int (Qdrant yêu cầu ID là int hoặc UUID)
                vector=vector,
                payload={
                    "student_id": student_id,  # vẫn giữ lại ID dạng string trong payload nếu cần
                    "name": name,
                    "math": math,
                    "literature": literature,
                    "role_access": role_access,
                }
            )
        ]
    )

def search_student(query_vector: list[float]):
    return qdrant_client.search(
        collection_name=qdrant_collection,
        query_vector=query_vector,
    )
