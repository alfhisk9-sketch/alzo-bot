from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from engine import get_stock_data
from ai_engine import get_ai_advice
import os

app = FastAPI()

# Make sure this line is present to link your 'static' folder
if not os.path.exists("static"):
    os.makedirs("static")

app.mount("/static", StaticFiles(directory="static"), name="static")

# This is the "Root" route that loads your dashboard
@app.get("/")
def read_index():
    return FileResponse('static/index.html')

@app.get("/analyze/{symbol}")
def analyze(symbol: str):
    data = get_stock_data(symbol)
    if data:
        data['ai_recommendation'] = get_ai_advice(data)
    return data

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)