from fastapi import FastAPI
from app.database import initdb
from app.routes.routes import router


app = FastAPI()



@app.get("/health")
def check_health():
    return {"message": "to vivo"}


@app.on_event("startup")
async def on_starup():
    await initdb()

app.include_router(router)