from fastapi import FastAPI, Query
from datetime import datetime

app = FastAPI(
    title="Company Live Data API",
    version="1.0.0"
)

PRODUCTS = {
    "headphones": {
        "price": "₹12,499",
        "stock": "In stock"
    },
    "smartwatch": {
        "price": "₹8,999",
        "stock": "Limited stock"
    },
    "earbuds": {
        "price": "₹4,999",
        "stock": "Out of stock"
    }
}

@app.get("/lookup")
def lookup(query: str = Query(...)):
    key = query.lower().strip()

    if key not in PRODUCTS:
        return {
            "found": False,
            "message": "No data available",
            "last_updated": datetime.utcnow().isoformat()
        }

    return {
        "found": True,
        "item": key,
        "price": PRODUCTS[key]["price"],
        "stock": PRODUCTS[key]["stock"],
        "last_updated": datetime.utcnow().isoformat()
    }
