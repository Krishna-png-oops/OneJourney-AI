from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "OneJourney AI Running"}

@app.get("/route")
def route(source: str = "Home", destination: str = "College"):

    routes = [
        {
            "mode": "Metro + Walk",
            "time": 35,
            "cost": 30,
            "crowd": "Low",
            "co2": 130,
            "reason": "Fastest and most economical route."
        },
        {
            "mode": "Bus",
            "time": 45,
            "cost": 15,
            "crowd": "Medium",
            "co2": 90,
            "reason": "Cheapest option."
        },
        {
            "mode": "Bike Taxi",
            "time": 25,
            "cost": 70,
            "crowd": "None",
            "co2": 220,
            "reason": "Fastest travel time."
        }
    ]

    recommended = routes[0]

    return {
        "source": source,
        "destination": destination,
        "recommended": recommended,
        "all_routes": routes
    }