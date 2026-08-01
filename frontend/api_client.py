import httpx
from typing import Dict, Any, List

BACKEND_URL = "http://localhost:8000"

async def download_video(url: str) -> Dict[str, Any]:
    """
    Calls the backend API to download a YouTube video and retrieve its metadata.
    """
    async with httpx.AsyncClient(timeout=120.0) as client:
        response = await client.post(f"{BACKEND_URL}/download", json={'url': url})
        
        if response.status_code != 200:
            raise ValueError(f"Download failed (Status {response.status_code}): {response.text}")
            
        data = response.json()
        if data.get("status") != "success":
            raise ValueError("Download failed on backend processing.")
            
        return data["data"]

async def generate_clips(video_path: str, num_clips: int = 4, clip_duration: float = 15.0) -> List[Dict[str, Any]]:
    """
    Calls the backend API to slice a video file into multiple random clips.
    """
    payload = {
        'video_path': video_path,
        'num_clips': num_clips,
        'clip_duration': clip_duration
    }
    
    async with httpx.AsyncClient(timeout=300.0) as client:
        response = await client.post(f"{BACKEND_URL}/clips", json=payload)
        
        if response.status_code != 200:
            raise ValueError(f"Clip generation failed (Status {response.status_code}): {response.text}")
            
        data = response.json()
        if data.get("status") != "success":
            raise ValueError("Clip generation failed on backend processing.")
            
        return data["data"]
