import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Create the client
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

MODEL = "gemini-3.5-flash"


def generate_response(prompt):

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
        )

        return response.text

    except Exception as e:
        return (
            "⚠️ Gemini is currently unavailable or experiencing high demand. "
            "Please try again in a few moments."
        )