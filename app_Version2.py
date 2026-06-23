# ============================================================
#  🎙️ Voice Cloning Recipe Narrator — Hindi & Hinglish
#  LOCAL APP VERSION (run with: python app.py)
#  Model: Coqui XTTS-v2 (zero-shot voice cloning, open-source)
#  Hinglish ➜ Devanagari transliteration included
# ============================================================

import os
import re
import tempfile
import torch
import gradio as gr
from TTS.api import TTS
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

# Coqui requires explicit agreement to their model license (non-commercial CPML).
os.environ["COQUI_TOS_AGREED"] = "1"

# Pick GPU if available, otherwise fall back to CPU.
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
print(f"🔧 Loading XTTS-v2 on: {DEVICE.upper()}")
print("   (First run downloads ~1.8 GB of model weights — this is a one-time step.)")

tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(DEVICE)
print("✅ Model ready.")

# ---- Hinglish ➜ Devanagari transliteration -----------------
HINGLISH_NORMALIZE = {
    "pyaaz": "pyaaz", "pyaz": "pyaaz", "onion": "pyaaz",
    "tamatar": "TamaaTar", "tomato": "TamaaTar",
    "adrak": "adarak", "lehsun": "lahasun", "lahsun": "lahasun",
    "namak": "namak", "mirch": "mirch", "haldi": "haldii",
    "dhania": "dhaniyaa", "dhaniya": "dhaniyaa", "jeera": "jiiraa",
    "garam": "garam", "masala": "masaalaa", "masaala": "masaalaa",
    "tel": "tel", "oil": "tel", "ghee": "ghii", "paani": "paanii",
    "pani": "paanii", "chawal": "chaaval", "rice": "chaaval",
    "aata": "aaTaa", "atta": "aaTaa", "doodh": "duudh",
    "cheeni": "chiinii", "sugar": "chiinii", "dahi": "dahii",
    "kadhai": "kaDaahii", "kadai": "kaDaahii", "pan": "pain",
    "minute": "minaT", "minutes": "minaT", "low": "low", "high": "haai",
    "flame": "aanch", "aanch": "aanch", "pakao": "pakaao",
    "bhuno": "bhuuno", "bhunna": "bhuunaa", "mix": "miks",
}

def normalize_hinglish(text: str) -> str:
    def repl(match):
        word = match.group(0)
        return HINGLISH_NORMALIZE.get(word.lower(), word)
    return re.sub(r"[A-Za-z]+", repl, text)

def hinglish_to_devanagari(text: str) -> str:
    normalized = normalize_hinglish(text)
    return transliterate(normalized, sanscript.OPTITRANS, sanscript.DEVANAGARI)

# ---- Core inference function -------------------------------
def clone_and_speak(reference_audio, transcript, input_mode, show_preview):
    if reference_audio is None:
        raise gr.Error("Please upload a reference voice clip (6–30 seconds works best).")
    if not transcript or not transcript.strip():
        raise gr.Error("Please paste a recipe transcript to narrate.")

    text = transcript.strip()
    if input_mode == "Hinglish (Roman script)":
        text = hinglish_to_devanagari(text)

    preview = text if show_preview else gr.update()

    out_path = os.path.join(tempfile.gettempdir(), "narration.wav")
    tts.tts_to_file(
        text=text,
        speaker_wav=reference_audio,
        language="hi",
        file_path=out_path,
    )
    return out_path, preview

# ---- Gradio UI ---------------------------------------------
with gr.Blocks(theme=gr.themes.Soft(), title="Voice Cloning Recipe Narrator") as demo:
    gr.Markdown(
        """
        # 🎙️ Voice Cloning Recipe Narrator
        Clone a voice from a short clip and narrate your recipe in **Hindi** or **Hinglish**.
        Type in Roman script and let the app convert it to Devanagari for accurate pronunciation.
        """
    )

    with gr.Row():
        with gr.Column(scale=1):
            reference_audio = gr.Audio(
                label="① Reference voice clip (drag & drop)",
                sources=["upload", "microphone"],
                type="filepath",
            )
            input_mode = gr.Radio(
                label="② Input language / script",
                choices=["Hindi (हिंदी)", "Hinglish (Roman script)"],
                value="Hinglish (Roman script)",
            )
            transcript = gr.Textbox(
                label="③ Recipe transcript",
                placeholder=(
                    "Hinglish: Pehle kadhai mein thoda tel garam karein, "
                    "phir pyaaz aur adrak daalein...\n"
                    "हिंदी: पहले कड़ाही में थोड़ा तेल गरम करें..."
                ),
                lines=10,
            )
            show_preview = gr.Checkbox(
                label="Show Devanagari preview (for Hinglish input)",
                value=True,
            )
            generate_btn = gr.Button("🎧 Generate Narration", variant="primary")

        with gr.Column(scale=1):
            output_audio = gr.Audio(
                label="Generated narration (play & download)",
                type="filepath",
                interactive=False,
            )
            devanagari_preview = gr.Textbox(
                label="Devanagari preview (what the model actually reads)",
                lines=6,
                interactive=False,
            )
            gr.Markdown(
                "💡 **Tip:** Hinglish conversion is automatic but heuristic. "
                "If a word sounds off, tweak its spelling or switch to **Hindi** mode "
                "and paste Devanagari directly."
            )

    generate_btn.click(
        fn=clone_and_speak,
        inputs=[reference_audio, transcript, input_mode, show_preview],
        outputs=[output_audio, devanagari_preview],
    )

# ---- Launch locally ----------------------------------------
if __name__ == "__main__":
    # Local app: served at http://127.0.0.1:7860
    # Set share=True if you also want a temporary public link for phone access.
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False,
        inbrowser=True,
    )