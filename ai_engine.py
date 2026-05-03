from google import genai  # Ensure it says 'from google'
import os
from dotenv import load_dotenv

load_dotenv()

# Updated client initialization
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def get_ai_advice(stock_data):
    try:
        # Using the updated 2026 stable model string
        response = client.models.generate_content(
            model="gemini-2.0-flash", 
            contents=f"Analyze {stock_data['symbol']} at price {stock_data['price']}. RSI: {stock_data['rsi']}, Trend: {stock_data['trend']}."
        )
        return response.text
    except Exception as e:
        return f"AI Logic Error: {str(e)}"