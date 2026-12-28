import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from deepeval.models import GPTModel

load_dotenv()


#model = init_chat_model("google/gemma-4-26b-a4b-it:free")
#model = init_chat_model("groq:openai/gpt-oss-120b")
#model = init_chat_model("meta/muse-ember-1.1")


model = init_chat_model(
    model="gemini-3.5-flash-lite",
    model_provider="google_genai",
    api_key=os.getenv("GOOGLE_API_KEY"),  # Or os.getenv("GOOGLE_API_KEY")
    max_retries=5,
)




eval_model = GPTModel(
    model="openai/gpt-oss-120b",  # Or "llama-3.3-70b-versatile"
    api_key=os.getenv("GROQ_API_KEY01"),
    base_url="https://api.groq.com/openai/v1",
)

#response = model.invoke("Tell me something about about sun")
#print(response.text)