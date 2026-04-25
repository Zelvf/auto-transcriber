# 🤖 Auto-Transcriber: AI-Powered Media Intelligence

A sophisticated CLI utility that leverages OpenAI's Whisper model to perform high-accuracy speech-to-text transcription. Designed to process both raw audio and video containers seamlessly.

---

### 🔬 Technical Implementation
This tool implements an automated pipeline that bridges media processing with machine learning inference.

*   **Multimodal Input Handling:** Automatically detects video containers (`.mp4`, `.mkv`, etc.) and performs a Just-In-Time (JIT) audio extraction for the inference engine.
*   **Neural Inference Engine:** Powered by OpenAI’s **Whisper Neural Network**, supporting 99+ languages and varying model sizes (Tiny, Base, Small, Medium, Large).
*   **Automatic Cleanup:** Implements a temporary file management system to ensure audio extraction buffers are purged after transcription, maintaining local storage hygiene.
*   **Unicode Persistence:** Outputs transcripts in UTF-8 encoded text files to preserve non-ASCII characters and linguistic nuances.

### 🛠️ Core Stack
*   **Model:** OpenAI Whisper
*   **Media Processing:** MoviePy (FFmpeg)
*   **Language:** Python 3.x
*   **Domain:** Artificial Intelligence, NLP, Media Automation

---

### 🚀 Usage

#### Prerequisites
This tool requires **FFmpeg** installed on your system.
```bash
pip install openai-whisper moviepy
```

#### Running the Transcriber
Simply point the script at any video or audio file:
```bash
python transcribe.py meeting_recording.mp4
```
The AI will process the audio and save a matching `.txt` file in the same directory.

---

### 📂 Model Sizes
The tool defaults to the `base` model for speed. You can modify `transcribe.py` to use larger models for higher accuracy:
*   `tiny`: Blazing fast, lower accuracy.
*   `base`: Balanced (Default).
*   `medium/large`: High precision, requires more RAM/GPU.

---
<p align="center">
  <sub>Part of the <b>zelvf</b> Internal Tooling Library. 🔌 🤖</sub>
</p>
