import streamlit as st
import os
import random
from gtts import gTTS
import time

# -------------------------------
# Text Rewriting Function
# -------------------------------

def rewrite_text(original_text, tone):
    """
    Simulates tone-based rewriting.
    Later replace this with IBM Watsonx Granite LLM API.
    """
    if tone == "Neutral":
        return original_text  # unchanged
    
    elif tone == "Suspenseful":
        suspense_phrases = [
            "The air grew colder, and a shadow crept closer...",
            "Suddenly, a faint sound echoed in the distance.",
            "Every heartbeat pounded like thunder in the silence.",
        ]
        return (
            "🔪 Suspenseful Rewrite 🔪\n\n"
            + original_text
            + "\n\n" 
            + random.choice(suspense_phrases)
        )
    
    elif tone == "Inspiring":
        inspiring_phrases = [
            "🌟 Believe in the strength within you!",
            "✨ Every ending is the beginning of something greater.",
            "💫 The light of hope always shines, even in darkness.",
        ]
        return (
            "🌟 Inspiring Rewrite 🌟\n\n"
            + original_text
            + "\n\n"
            + random.choice(inspiring_phrases)
        )
    
    return original_text


# -------------------------------
# TTS Function
# -------------------------------

def generate_audio(text, voice):
    """
    Temporary TTS using gTTS (Google Text-to-Speech).
    Creates unique file each run.
    """
    timestamp = int(time.time())
    output_file = f"output_{voice}_{timestamp}.mp3"
    try:
        tts = gTTS(text=text, lang="en")
        tts.save(output_file)
        return output_file
    except Exception as e:
        st.error(f"❌ TTS generation failed: {e}")
        return None


# -------------------------------
# Streamlit App UI
# -------------------------------

st.set_page_config(page_title="EchoVerse – AI Audiobook Tool", layout="wide")

st.title("🎧 EchoVerse – AI-Powered Audiobook Creation")
st.markdown("Transform your text into expressive, natural-sounding audiobooks with customizable tone and voice.")

# Step 1: Text input
st.subheader("Step 1: Provide your text")
upload_option = st.radio("Choose input method:", ["Paste Text", "Upload .txt File"])

user_text = ""

if upload_option == "Paste Text":
    user_text = st.text_area("Paste your text below:", height=200)
elif upload_option == "Upload .txt File":
    uploaded_file = st.file_uploader("Upload a .txt file", type=["txt"])
    if uploaded_file:
        user_text = uploaded_file.read().decode("utf-8")

# Step 2: Tone selection
st.subheader("Step 2: Choose narration tone")
tone = st.selectbox("Select Tone:", ["Neutral", "Suspenseful", "Inspiring"])

# Step 3: Voice selection
st.subheader("Step 3: Choose narration voice")
voice = st.selectbox("Select Voice:", ["Lisa", "Michael", "Allison"])

# Step 4: Generate audiobook
if st.button("Generate Audiobook") and user_text.strip():
    with st.spinner("Rewriting text with AI..."):
        rewritten_text = rewrite_text(user_text, tone)

    st.subheader("📖 Side-by-Side Text Comparison")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("*Original Text*")
        st.write(user_text)

    with col2:
        st.markdown(f"{tone} Version**")
        st.write(rewritten_text)

    with st.spinner("Generating narration with TTS..."):
        audio_file = generate_audio(rewritten_text, voice)

    if audio_file and os.path.exists(audio_file):
        st.subheader("🔊 Listen to Narration")
        st.audio(audio_file, format="audio/mp3")

        with open(audio_file, "rb") as f:
            st.download_button(
                label="📥 Download MP3",
                data=f,
                file_name="audiobook.mp3",
                mime="audio/mp3"
            )
    else:
        st.error("❌ No audio generated.")
else:
    st.info("Please enter or upload text to begin.")