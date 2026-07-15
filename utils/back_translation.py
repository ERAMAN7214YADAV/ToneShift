from utils.llm import generate_response


def back_translate(rewritten_text):
    """
    Convert rewritten text back into neutral English.
    """

    prompt = f"""
You are an expert editor.

Convert the following text into simple, neutral English.

Requirements:
- Preserve the exact meaning.
- Do not summarize.
- Do not change facts.
- Only return the rewritten text.

Text:

{rewritten_text}
"""

    return generate_response(prompt)