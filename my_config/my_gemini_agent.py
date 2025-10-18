from decouple import config
from agents import AsyncOpenAI, OpenAIChatCompletionsModel

# ✅ Load API keys from .env or system environment
GEMINI_API_KEY = config("GEMINI_API_KEY", default=None)
GEMINI_BASE_URL = config("GEMINI_BASE_URL", default=None)

# ✅ Create the OpenAI-compatible Gemini client
gemini_client = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url=GEMINI_BASE_URL
)

# ✅ Define the model you’ll use
GEMINI_MODEL = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=gemini_client
)
