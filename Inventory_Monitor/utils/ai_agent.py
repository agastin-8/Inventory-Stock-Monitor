
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()


def generate_reorder_draft(low_stock, prompt):

    if low_stock.empty:
        return "All products have sufficient stock."

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "Error: Groq API key not found in .env file."

    try:
        client = Groq(api_key=api_key)

        product_details = low_stock[
            ["Product", "Quantity", "Price"]
        ].to_string(index=False)

        system_prompt = """
        You are an inventory management assistant.

        Your task is to generate professional reorder messages.

        Rules:
        1. Mention all low-stock products.
        2. Include their current quantities.
        3. Write a clear and professional message.
        4. Follow the user's additional instructions.
        5. Never invent stock quantities or prices.
        6. Do not claim that an order has been placed.
        """

        user_prompt = f"""
        Low-stock inventory:

        {product_details}

        Additional instructions:
        {prompt}

        Generate a professional reorder message.
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"AI Generation Error: {e}"
