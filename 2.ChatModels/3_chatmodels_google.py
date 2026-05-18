from langchain_google_genai import ChatGoogleGenerativeAI

model = ChatGoogleGenerativeAI(
    model="Gemini",
    google_api_key="AIzaSyDBPRZ5qsaCXeB-Iomlt3ZwjlhpWQR-_nU"
)

result = model.invoke("What is the capital of India?")
print(result.content)
