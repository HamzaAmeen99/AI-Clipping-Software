from nicegui import ui
import yt_dlp
import httpx

async def send_data():

    async with httpx.AsyncClient() as client:

        payload = {
            'url': 'lcsnalbsckjabskjcb'
        }
        response = await client.post('http://localhost:8000/download', json=payload)
        data = response.json()
        ui.label(response.text)

def download_youtube_subtitles(video_url: str):
    ydl_opts = {
    "format": "bestvideo+bestaudio/best",
    "outtmpl": "downloads/%(title)s.%(ext)s",
    "noplaylist": True,

    # Subtitle options
    "writesubtitles": True,
    "writeautomaticsub": True,
    "subtitleslangs": ["en"],
    "subtitlesformat": "srt",
}

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])
        print("Subtitles downloaded successfully!")
    except Exception as e:
        print(f"An error occurred: {e}")

ui.button('Get Response', on_click=download_youtube_subtitles('https://www.youtube.com/watch?v=y7si6iAo0Vo&t=262s'))
ui.run(port=8001)