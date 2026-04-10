import sys
try:
    import audioop
except ImportError:
    try:
        import audioop_lts
        sys.modules["audioop"] = audioop_lts
    except ImportError:
        pass 
# ------------------------------------------------

import os
import subprocess
import imageio_ffmpeg as ffmpeg_tool
import ffmpeg
from dotenv import load_dotenv

load_dotenv()

print("--- Script Starting ---")

input_file = os.getenv("INPUT_FILE", "audio.mp3")
output_file = os.getenv("OUTPUT_FILE", "audio_converted.wav")

if os.path.exists(input_file):
    try:
        print(f"Found {input_file}. Converting...")
        
        # Convert using ffmpeg
        (
            ffmpeg
            .input(input_file)
            .output(output_file)
            .overwrite_output()
            .run(cmd=ffmpeg_tool.get_ffmpeg_exe())
        )
        
        print("--- CONVERSION COMPLETE! ---")
        print(f"File created: {os.path.abspath(output_file)}")
    except Exception as e:
        print(f"CONVERSION ERROR: {e}")
else:
    print(f"ERROR: Cannot find {input_file}")

print("--- Script Finished ---")