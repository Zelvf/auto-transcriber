import os
import sys
import whisper
from moviepy.editor import VideoFileClip
import warnings

# Suppress standard FP16 warnings on CPU
warnings.filterwarnings("ignore", message="FP16 is not supported on CPU; using FP32 instead")

class AutoTranscriber:
    def __init__(self, model_size="base"):
        print(f"🤖 Loading AI Model ({model_size})...")
        self.model = whisper.load_model(model_size)

    def extract_audio(self, video_path):
        """Extracts audio from video to a temporary mp3 file."""
        print(f"🎬 Extracting audio from video...")
        audio_temp = "temp_audio_for_transcription.mp3"
        video = VideoFileClip(video_path)
        video.audio.write_audiofile(audio_temp, logger=None)
        video.close()
        return audio_temp

    def transcribe(self, input_path):
        """Transcribes the given audio or video file."""
        temp_file = None
        
        # If it's a video, extract audio first
        ext = os.path.splitext(input_path)[1].lower()
        if ext in ['.mp4', '.mkv', '.avi', '.mov', '.webm']:
            temp_file = self.extract_audio(input_path)
            target_path = temp_file
        else:
            target_path = input_path

        print(f"📝 Transcribing: {os.path.basename(input_path)}...")
        result = self.model.transcribe(target_path)
        
        # Save output to .txt
        output_path = os.path.splitext(input_path)[0] + ".txt"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(result["text"].strip())

        # Cleanup temp file
        if temp_file and os.path.exists(temp_file):
            os.remove(temp_file)

        print(f"✅ Transcription complete! Saved to: {output_path}")
        return output_path

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python transcribe.py <path_to_video_or_audio>")
    else:
        file_path = sys.argv[1]
        if not os.path.exists(file_path):
            print(f"❌ Error: File '{file_path}' not found.")
            sys.exit(1)

        transcriber = AutoTranscriber()
        transcriber.transcribe(file_path)
