from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import random  # ✅ Needed for random.sample()

app = FastAPI()

# ✅ Load CSV once when the app starts
df = pd.read_csv("C:/Users/ayesh/OneDrive/Desktop/ABC/edtech_adaptive_learning_dataset.csv")

class from_inp(BaseModel):
    user_id: int
    topic: str
    time_spent: int
    quiz_score: int
    preference: str
    feedback: str
    rating: int

@app.post("/submit")
def form_submit(data: from_inp):
    global df  # ✅ Use 'global' so df is updated globally
    new_data = pd.DataFrame([data.dict()])
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv("C:/Users/ayesh/OneDrive/Desktop/ABC/edtech_adaptive_learning_dataset.csv", index=False)
    return {"message": "Data submitted successfully"}

@app.get("/get_recommend")
def recommend(userid: int):
    user = df[df["user_id"] == userid]
    if user.empty:
        return {"message": "User not found"}

    visited_topics = user["topic"].unique().tolist()
    all_topics = df["topic"].unique().tolist()
    not_visited = list(set(all_topics) - set(visited_topics))

    if not not_visited:
        return {"message": "User has visited all topics"}

    rec = random.sample(not_visited, k=min(3, len(not_visited)))
    return {"recommend": rec}
