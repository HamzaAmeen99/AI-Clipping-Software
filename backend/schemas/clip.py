from pydantic import BaseModel, Field

class ClipRequest(BaseModel):
    video_path: str = Field(..., description="Absolute path of the video file to clip")
    num_clips: int = Field(4, description="Number of random clips to generate")
    clip_duration: float = Field(15.0, description="Duration of each clip in seconds")
