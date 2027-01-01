import os
from dotenv import load_dotenv
from google import genai

# load vars from .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")


client = genai.Client()

interaction = client.interactions.create(
    model="gemini-helium",
    input="Explain how AI works in a few words"
)
print(interaction.output_text)