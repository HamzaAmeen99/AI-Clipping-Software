from fastapi import APIRouter, HTTPException
from fastapi.concurrency import run_in_threadpool

from schemas.download import DownloadRequest
from services.downloader import downloader_service 

router = APIRouter()

@router.post('/download')
async def download(payload: DownloadRequest):
    url = str(payload.url)

    try:
        # Run blocking yt-dlp download in a separate threadpool to avoid freezing the event loop
        result = await run_in_threadpool(downloader_service.download_video, url)
        return {
            "status": "success",
            "data": result
        }
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )