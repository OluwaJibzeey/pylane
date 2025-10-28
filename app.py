from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {"message":"my api is fast and running"}
