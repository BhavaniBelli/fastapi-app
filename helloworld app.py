from fastapi import FastAPI

app = FastAPI()

# 👉 GET /hello
@app.get("/hello")
async def hello():
    return {"message": "Hello World"}

# 👉 GET /items/{id}
@app.get("/items/{id}")
