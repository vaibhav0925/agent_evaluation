from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()
model = init_chat_model("groq:openai/gpt-oss-120b")
#model = init_chat_model("meta/muse-ember-1.1")

eval_model = init_chat_model(
    "meta/muse-ember-1.1:free",
    model_provider="openrouter",
)

#response = model.invoke("Tell me something about about sun")
#print(response.text)