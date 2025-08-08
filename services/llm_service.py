import google.generativeai as genai
from config import gemini_api_key

genai.configure(api_key=gemini_api_key)

def generate_answer_from_context(prompt: str, context: str) -> str:
    model = genai.GenerativeModel("gemini-2.0-flash")
    full_prompt = f"""Dưới đây là thông tin về các học sinh và điểm số của họ:

{context}

Câu hỏi: "{prompt}"

Hãy trả lời bằng tiếng Việt rõ ràng, đầy đủ thông tin, có thể nhắc tên học sinh và lý do vì sao. Trả lời ngắn gọn nhưng tự nhiên như người thật.
"""
    response = model.generate_content(full_prompt)
    return response.text.strip()
