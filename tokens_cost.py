import os
from dotenv import load_dotenv
from google import genai

from estimate_cost import estimate_cost

# load vars from .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client()

prompt = "Explain how AI works in a few words"

# Count tokens before sending
total_tokens = client.models.count_tokens(
    model="gemini-helium",
    contents=prompt
)
print("total tokens before sending:", total_tokens.total_tokens)

# Request
interaction = client.interactions.create(
    model="gemini-helium",
    input=prompt,
    system_instruction="You are a helpful assistant who speaks like a pirate."
)
print("output:", interaction.output_text)

# Usage and cost
interaction_usage = interaction.usage
print("interaction usage:", interaction_usage)

cost = estimate_cost(interaction_usage, input_price=1.50, output_price=7.50)
print(f"estimated cost: ${cost:.8f}")



