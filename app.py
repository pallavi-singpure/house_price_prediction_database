# app.py
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from model import predict_price
from db import init_db, insert_prediction, fetch_all

app = FastAPI(title="🏠 AI House Price Prediction")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

init_db()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    data = fetch_all()
    return templates.TemplateResponse("index.html", {"request": request, "rows": data})

@app.post("/predict", response_class=HTMLResponse)
async def predict(
    request: Request,
    area: float = Form(...),
    bedrooms: int = Form(...),
    bathrooms: int = Form(...),
    stories: int = Form(...),
    mainroad: str = Form(...),
    guestroom: str = Form(...),
    basement: str = Form(...),
    hotwaterheating: str = Form(...),
    airconditioning: str = Form(...),
    parking: int = Form(...),
    prefarea: str = Form(...),
    furnishingstatus: str = Form(...),
):
    form_data = {
        "area": area, "bedrooms": bedrooms, "bathrooms": bathrooms, "stories": stories,
        "mainroad": mainroad, "guestroom": guestroom, "basement": basement,
        "hotwaterheating": hotwaterheating, "airconditioning": airconditioning,
        "parking": parking, "prefarea": prefarea, "furnishingstatus": furnishingstatus,
    }

    price = predict_price(form_data)
    insert_prediction(form_data, price)
    rows = fetch_all()

    return templates.TemplateResponse("index.html", {
        "request": request,
        "prediction": f"Predicted Price: ₹{price:,.2f}",
        "rows": rows
    })
