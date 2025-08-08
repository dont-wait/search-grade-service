# routes/init.py
import json
from services.embed_service import get_embedding
from services.vector_service import upsert_student

def init_data_from_file(file_path="grades.json"):
    with open(file_path, 'r', encoding='utf-8') as f:
        students = json.load(f)
    for s in students:
        text_for_embedding = f"{s['name']} Toán:{s['math']} Văn:{s['literature']}"
        vector = get_embedding(text_for_embedding)
        upsert_student(
            student_id=s["student_id"],
            name=s["name"],
            math=s["math"],
            literature=s["literature"],
            role_access=s["role_access"],
            vector=vector
        )
    print(f"✅ Đã khởi tạo {len(students)} học sinh từ file {file_path}")    
    return len(students)
