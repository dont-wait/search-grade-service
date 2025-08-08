from fastapi import FastAPI
from pydantic import BaseModel
from services.embed_service import get_embedding
from services.vector_service import search_student, create_collection_if_not_exists
from services.llm_service import generate_answer_from_context
from routes.init import init_data_from_file

app = FastAPI()

create_collection_if_not_exists()
init_data_from_file()

class PromptRequest(BaseModel):
    prompt: str

@app.post("/ask")
def ask_with_rag(req: PromptRequest):
    # 1. Encode prompt thành vector
    query_vector = get_embedding(req.prompt)

    # 2. Tìm dữ liệu liên quan trong Qdrant
    results = search_student(query_vector)

    # 3. Lấy context từ các kết quả tìm được
    context = "\n".join([
        f"{r.payload['name']}, Toán: {r.payload['math']}, Văn: {r.payload['literature']}"
        for r in results
    ])

    # 4. Gửi prompt + context vào Gemini
    answer = generate_answer_from_context(prompt=req.prompt, context=context)

    return {
        "prompt": req.prompt,
        "context": context,
        "answer": answer
    }
