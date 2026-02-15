from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "FastAPI deployment is working!"}

@app.get("/predict")
def predict(value: float):
    prediction = value * 2
    return {"input": value, "prediction": prediction}
