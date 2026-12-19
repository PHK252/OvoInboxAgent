from dotenv import load_dotenv
from adaption import Adaption

load_dotenv()

client = Adaption()

response = client.responses.create(
    model="qwen3.5-397b",
    instructions="You are an AI assistant helping a talent manager.",
    input="Classify this email in one sentence: A fitness brand offers $3,000 for two Instagram Reels.",
)

print(response.output_text)