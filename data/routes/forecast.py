from fastapi import APIRouter
import pandas as pd
from prophet import Prophet

router = APIRouter()

@router.get("/forecast")
def get_forecast():
    # CSV read
    df = pd.read_csv("../sales.csv")

    # Prophet format
    df = df.rename(columns={
        "date": "ds",
        "revenue": "y"
    })

    # Model train
    model = Prophet()
    model.fit(df[["ds", "y"]])

    # Future 7 days
    future = model.make_future_dataframe(periods=7)

    # Prediction
    forecast = model.predict(future)

    # Last 7 days output
    result = forecast[["ds", "yhat"]].tail(7)

    # JSON response
    return result.rename(columns={
        "ds": "date",
        "yhat": "predicted_revenue"
    }).to_dict(orient="records")