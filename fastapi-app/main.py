from fastapi import FastAPI

app = FastAPI(title="Launchpad FastAPI demo")


@app.get("/")
def root():
    return {"message": "FastAPI demo running on Launchpad"}


@app.get("/api/items/{item_id}")
def get_item(item_id: int):
    return {"item_id": item_id, "name": f"item-{item_id}"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
