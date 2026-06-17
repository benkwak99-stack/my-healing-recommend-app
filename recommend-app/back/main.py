from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class UserInput(BaseModel):
    goal: str
    days: int
    place: str

@app.post("/recommend")
def recommend(data: UserInput):
    if data.goal == "다이어트":
        result = "유산소 + 가벼운 근력 운동 추천"
    elif data.goal == "근육 증가":
        result = "웨이트 트레이닝 추천"
    else:
        result = "가벼운 스트레칭 추천"

    return {"result": result}
