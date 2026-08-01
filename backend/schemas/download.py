from pydantic import BaseModel, field_validator
import re

# Match regular YouTube URLs, shorts, mobile, and short links (youtu.be)
YOUTUBE_REGEX = re.compile(
    r'^(https?://)?(www\.)?(youtube\.com|youtu\.be|m\.youtube\.com)/.+$'
)

class DownloadRequest(BaseModel):
    url: str
    
    @field_validator('url')
    @classmethod
    def validate_url(cls, value: str) -> str:
        url_str = value.strip()
        
        # If the user did not provide a scheme, prepend https://
        if not url_str.startswith(('http://', 'https://')):
            url_str = 'https://' + url_str

        # Validate with the YouTube regex
        if not YOUTUBE_REGEX.match(url_str):
            raise ValueError('The provided link must be a valid YouTube URL')

        return url_str
