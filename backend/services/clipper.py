import os
import random
import subprocess
from pathlib import Path
from typing import List, Dict

class ClipperService:
    def __init__(self):
        current_dir = Path(__file__).resolve().parent
        # Store clips in a 'clips' directory parallel to 'downloads'
        self.clips_path = current_dir.parent / 'clips'
        self.clips_path.mkdir(exist_ok=True, parents=True)

    def get_video_duration(self, video_path: str) -> float:
        """
        Use ffprobe to extract the precise duration of the video.
        """
        cmd = [
            'ffprobe', 
            '-v', 'error', 
            '-show_entries', 'format=duration', 
            '-of', 'default=noprint_wrappers=1:nokey=1', 
            video_path
        ]
        try:
            result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
            return float(result.stdout.strip())
        except Exception as e:
            print(f"Error getting video duration via ffprobe: {e}")
            return 0.0

    def make_clips(self, video_path: str, num_clips: int = 4, clip_duration: float = 15.0) -> List[Dict[str, any]]:
        """
        Generate `num_clips` random clips of `clip_duration` from the video at `video_path`.
        """
        if not os.path.exists(video_path):
            raise FileNotFoundError(f"Video file not found at: {video_path}")
            
        total_duration = self.get_video_duration(video_path)
        if total_duration <= 0:
            raise ValueError("Could not determine video duration or the video is empty")
            
        # Ensure clip_duration is not longer than total duration
        if clip_duration > total_duration:
            clip_duration = total_duration

        video_path_obj = Path(video_path)
        base_name = video_path_obj.stem
        ext = video_path_obj.suffix

        generated_clips = []
        
        # Calculate random start times within bounds [0, total_duration - clip_duration]
        max_start = max(0.0, total_duration - clip_duration)
        
        start_times = []
        for _ in range(num_clips):
            start = random.uniform(0.0, max_start)
            start_times.append(start)
            
        # Sort start times to output clips in chronological order
        start_times.sort()

        for i, start_time in enumerate(start_times, 1):
            clip_filename = f"{base_name}_clip_{i}.mp4"
            clip_output_path = self.clips_path / clip_filename
            
            # Fast seek (-ss before -i) and copy codec (-c copy) for rapid clipping
            cmd = [
                'ffmpeg', '-y',
                '-ss', f"{start_time:.3f}",
                '-i', video_path,
                '-t', f"{clip_duration:.3f}",

                # Crop center to 9:16 and resize to 1080x1920
                '-vf', 'crop=ih*9/16:ih,scale=1080:1920',

                # Re-encode video and audio
                '-c:v', 'libx264',
                '-preset', 'superfast',
                '-crf', '23',
                '-c:a', 'aac',

                str(clip_output_path)
            ]
            
            try:
                subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
                generated_clips.append({
                    "clip_index": i,
                    "filename": clip_filename,
                    "path": str(clip_output_path),
                    "start_time": round(start_time, 2),
                    "duration": round(clip_duration, 2)
                })
            except subprocess.CalledProcessError:
                # If copy fails (e.g. stream compatibility or keyframe seek issues), fall back to re-encoding
                cmd_reencode = [
                    'ffmpeg', '-y',
                    '-ss', f"{start_time:.3f}",
                    '-i', video_path,
                    '-t', f"{clip_duration:.3f}",
                    '-c:v', 'libx264',
                    '-preset','superfast',
                    '-crf', '23',
                    '-c:a', 'aac',
                    str(clip_output_path)
                ]
                try:
                    subprocess.run(cmd_reencode, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
                    generated_clips.append({
                        "clip_index": i,
                        "filename": clip_filename,
                        "path": str(clip_output_path),
                        "start_time": round(start_time, 2),
                        "duration": round(clip_duration, 2)
                    })
                except Exception as ex:
                    print(f"Failed to generate clip {i} even with re-encoding: {ex}")
                    
        return generated_clips

clipper_service = ClipperService()