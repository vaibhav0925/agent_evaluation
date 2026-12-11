from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()
model = init_chat_model("google_genai:gemini-4-hydrogen")

#response = model.invoke("Tell me something about about sun")
#print(response.text)