from fastapi import FastAPI
from routers.download import router as download_router
from routers.clip import router as clip_router


app = FastAPI()

app.include_router(download_router)
app.include_router(clip_router)