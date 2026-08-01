from fastapi import APIRouter, HTTPException
from fastapi.concurrency import run_in_threadpool
from schemas.clip import ClipRequest
from services.clipper import clipper_service

router = APIRouter()

@router.post('/clips')
async def generate_clips(payload: ClipRequest):
    try:
        # Run blocking ffmpeg/ffprobe operations inside a threadpool to prevent blocking the main event loop
        clips = await run_in_threadpool(
            clipper_service.make_clips,
            payload.video_path,
            payload.num_clips,
            payload.clip_duration
        )
        return {
            "status": "success",
            "data": clips
        }
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred while generating clips: {str(e)}")