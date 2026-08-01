from nicegui import ui
from typing import Dict, Any

def render_hero():
    """
    Renders the Hero header section of the dashboard.
    """
    ui.label("AI Video Engine").classes("badge-glow")
    ui.html("""
        <h1 class="title-main">
            Turn long videos into
            <span class="gradient-text">viral clips</span>
            in seconds
        </h1>
    """)
    ui.label(
        "Leverage AI to find viral moments, generate captions, "
        "and create short-form content automatically."
    ).classes("sub-title")

def render_clip_card(clip: Dict[str, Any]):
    """
    Renders a single generated video clip inside a styled glassmorphic card.
    """
    with ui.column().classes("glass clip-card"):
        ui.label(f"Clip {clip['clip_index']}").style("font-size: 18px; font-weight: 600; color: white;")
        
        # NiceGUI video player component using the statically mapped clips directory path
        ui.video(f"/static/clips/{clip['filename']}").classes("clip-video")
        
        ui.label(f"Start Time: {clip['start_time']}s").classes("clip-meta-label")
        ui.label(f"Duration: {clip['duration']}s").classes("clip-meta-label")
