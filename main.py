
from clipsai import ClipsAI
from clipsai.utils import ffmpeg_burn_captions

video = "test.mp4"
clips = ClipsAI.from_video(video).generate_clips(10)
for i, clip in enumerate(clips):
    ffmpeg_burn_captions(clip.path, f"viral_{i}.mp4")