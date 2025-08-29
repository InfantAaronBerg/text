import os
import streamlit as st
import uuid
from gtts import gTTS

# --------------------------
# Function: Convert text to speech
# --------------------------
def text_to_speech(text, folder="audio_files"):
    if not os.path.exists(folder):
        os.makedirs(folder)

    # Unique filename for each request
    filename = f"output_{uuid.uuid4().hex}.mp3"
    filepath = os.path.join(folder, filename)

    # Convert text to speech
    tts = gTTS(text)
    tts.save(filepath)

    return filepath


# --------------------------
# Streamlit UI
# --------------------------
st.set_page_config(page_title="Text to Speech", page_icon="🎙️", layout="centered")

st.title("🎙️ Text to Speech App")

# Text input area
user_text = st.text_area("Enter text here:", placeholder="Type something...")

# Play button
if st.button("PLAY"):
    if user_text.strip() == "":
        st.warning("⚠️ Please enter some text.")
    else:
        filepath = text_to_speech(user_text)
        with open(filepath, "rb") as audio_file:
            st.audio(audio_file.read(), format="audio/mp3")
