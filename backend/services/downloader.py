from pathlib import Path
import yt_dlp
import os

class DownloadService:

    def __init__(self):
        current_dir = Path(__file__).resolve().parent
        self.download_path = current_dir.parent / 'downloads'
        # Ensure the downloads directory exists
        self.download_path.mkdir(exist_ok=True, parents=True)

    def download_video(self, url: str):
        output_template = os.path.join(self.download_path, '%(title)s.%(ext)s')

        ydl_opts = {
            'format': "bestvideo+bestaudio/best",
            'outtmpl': output_template,
            'noplaylist': True
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                video_info = ydl.extract_info(url, download=True)
                if not video_info:
                    raise ValueError("Failed to extract video information.")
                
                filename = video_info.get("_filename") or ydl.prepare_filename(video_info)
                
                return {
                    "title": video_info.get("title"),
                    "id": video_info.get("id"),
                    "duration": video_info.get("duration"),
                    "ext": video_info.get("ext"),
                    "filename": filename
                }
        except Exception as e:
            raise RuntimeError(f"Failed to download video: {str(e)}")

downloader_service = DownloadService()