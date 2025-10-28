import joblib
import numpy as np
import os

from pyexpat import features

model = joblib.load("house_price_model.pkl")
scaler = joblib.load("scaler (1).pkl")

cat_map = {
    "mainroad": {"yes": 1, "no": 0},
    "guestroom": {"yes": 1, "no": 0},
    "basement": {"yes": 1, "no": 0},
    "hotwaterheating": {"yes": 1, "no": 0},
    "airconditioning": {"yes": 1, "no": 0},
    "prefarea": {"yes": 1, "no": 0},
    "furnishingstatus": {"unfurnished": 0, "semi-furnished": 1, "furnished": 2},
}

FEATUERS = ["area", "bedrooms", "bathrooms", "stories",
    "mainroad", "guestroom", "basement", "hotwaterheating",
    "airconditioning", "parking", "prefarea", "furnishingstatus"
]

def preprocess (data:dict):
    row=[]
    for f in FEATUERS:
        if f in cat_map:
            val =data.get(f,"").lower()
            row.append(cat_map[f].get(val,0))
        else:
            row.append(float(data.get(f,0)))
    arr = np.array([row])
    arr = scaler.transform(arr)
    return arr


def predict_price(data:dict):
    x = preprocess(data)
    pred = model.predict(x)
    return float(pred[0])
