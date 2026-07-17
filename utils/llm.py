# import os
# from dotenv import load_dotenv
# from google import genai

# # Load environment variables
# load_dotenv()

# # Create the client
# client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# MODEL = "gemini-3.5-flash"


# def generate_response(prompt):

#     try:
#         response = client.models.generate_content(
#             model=MODEL,
#             contents=prompt,
#         )

#         return response.text

#     except Exception as e:
#         return (
#             "⚠️ Gemini is currently unavailable or experiencing high demand. "
#             "Please try again in a few moments."
#         )




from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL = "llama-3.3-70b-versatile"


def generate_response(prompt):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
    )

    return response.choices[0].message.content