import os
import google.generativeai as genai

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("Set the GEMINI_API_KEY environment variable before running this app.")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

def analyze(products):

    prompt = f"""
    Analyze these products.

    Rank top products.

    Explain:
    - strengths
    - weaknesses
    - recommendation

    Products:
    {products}
    """

    response = model.generate_content(prompt)

    return response.text