import docx
import PyPDF2
from openai import OpenAI
from app.core.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)

class DocumentService:

    @staticmethod
    def extract_text(upload_file):
        if upload_file.filename.endswith(".pdf"):
            pdf_reader = PyPDF2.PdfReader(upload_file.file)
            return " ".join([page.extract_text() or "" for page in pdf_reader.pages])

        if upload_file.filename.endswith(".docx"):
            doc = docx.Document(upload_file.file)
            return " ".join([p.text for p in doc.paragraphs])

        if upload_file.filename.endswith(".txt"):
            return upload_file.file.read().decode("utf-8")

        return ""

    @staticmethod
    def summarize(text: str):
        response = client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "Summarize content for test case generation"},
                {"role": "user", "content": text}
            ]
        )

        return response.choices[0].message.content
