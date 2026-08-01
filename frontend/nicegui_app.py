from pathlib import Path
from nicegui import app, ui
from api_client import download_video, generate_clips
from components import render_hero, render_clip_card

# Setup static folder serving for clips
current_dir = Path(__file__).resolve().parent
clips_dir = current_dir.parent / 'backend' / 'clips'
clips_dir.mkdir(exist_ok=True, parents=True)
app.add_static_files('/static/clips', str(clips_dir))

# Read and load custom global CSS styles
css_file = current_dir / 'style.css'
if css_file.exists():
    with open(css_file, 'r', encoding='utf-8') as f:
        ui.add_head_html(f"<style>{f.read()}</style>")

# Render background ambient glow
ui.html('<div class="hero-glow"></div>')

async def send_data():
    url_val = url.value.strip() if url.value else ""
    if not url_val:
        ui.notify('Please enter a URL', type='negative')
        return

    # Clear previous clips / loader from the page
    results_container.clear()
    
    # Show dynamic progress spinner and label
    with results_container:
        ui.spinner(size='lg', color='blue').classes('q-mb-md')
        status_label = ui.label('Downloading video... This may take a moment.').style(
            'font-size: 18px; color: #a7b6d7; text-align: center;'
        )

    try:
        # Step 1: Download Video via Backend
        video_info = await download_video(url_val)
        
        # Step 2: Generate 4 Random Clips via Backend
        status_label.set_text("Video downloaded! Generating 4 random clips...")
        clips = await generate_clips(
            video_path=video_info["filename"],
            num_clips=4,
            clip_duration=15.0
        )
        
        # Clear loading widgets and render final results
        results_container.clear()
        with results_container:
            ui.html('<h2 style="font-size: 32px; font-weight: 700; margin-bottom: 24px;" class="gradient-text">Generated Clips</h2>')
            
            # Responsive container grid for clips
            with ui.row().classes('w-full justify-center').style('gap: 24px; max-width: 1200px;'):
                for clip in clips:
                    render_clip_card(clip)
                            
    except Exception as e:
        results_container.clear()
        ui.notify(f"An error occurred: {str(e)}", type='negative')

# ----------------------------------------------------
# Main Layout Construction
# ----------------------------------------------------
with ui.column().classes('w-full items-center justify-center').style('min-height: 100vh; gap: 32px; padding: 40px 20px;'):
    # Header Hero section
    render_hero()

    # Input Control Container
    with ui.row().classes("glass url-input-container items-center"):
        url = (
            ui.input(placeholder="Paste YouTube URL here...")
            .props("borderless")
            .classes("col")
            .style("flex: 1")
        )

        ui.button(
            "Generate Clips",
            on_click=send_data,
            icon="bolt",
        ).classes("btn-generate")

    # Dynamic results placeholder column
    results_container = ui.column().classes('w-full items-center').style(
        'margin-top: 40px; min-height: 200px; gap: 20px;'
    )

# Run NiceGUI app instance
ui.run(title="ClipAI")
