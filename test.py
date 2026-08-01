import subprocess

cmd = [
    'ffmpeg', '-y',
    '-ss', '15.97',
    '-i', r'G:\Personal\Work\Programming\Python\AI Clipping\backend\downloads\1 Minute Sample Video.webm',
    '-t', '15',

    # Crop center to 9:16 and resize to 1080x1920
    '-vf', 'crop=ih*9/16:ih,scale=1080:1920',

    # Re-encode video and audio
    '-c:v', 'libx264',
    '-preset', 'superfast',
    '-crf', '23',
    '-c:a', 'aac',

    r'G:\Personal\Work\Programming\Python\AI Clipping\backend\clips\clip1.mp4'
]
subprocess.run(cmd, check=True)