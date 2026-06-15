from fastapi import FastAPI
from pydantic import BaseModel
import pickle

app = FastAPI()

with open("model.pkl", "rb") as f:
    model = pickle.load(f)


class Student(BaseModel):
    marks: float


@app.get("/")
def home():
    return {"msg": "Student Prediction-Api"}


@app.post("/predict")
def predict(data: Student):
    prediction = model.predict([[data.marks]])
    result = "pass" if prediction[0] == 1 else "fail"
    return {"marks": data.marks, "prediction": result}