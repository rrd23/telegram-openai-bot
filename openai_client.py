from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def get_openai_response(history):
    response = client.responses.create(
        model="gpt-4o-mini",
        input=history
    )
    return response.output_text
