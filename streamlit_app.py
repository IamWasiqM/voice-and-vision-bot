import streamlit as st
import os
import tempfile
from dotenv import load_dotenv

# Import corrected modules
from voice_of_the_docter import text_to_speech_with_gtts
from voice_of_the_patient import transcribe_with_groq
from brain_of_the_docter import encode_image, analyze_image_with_query

load_dotenv()

st.set_page_config(page_title="AI Medical Dashboard", layout="wide")

# Styling
st.markdown("""
    <style>
    .report-box { background-color: #1e1e1e; padding: 20px; border-radius: 10px; border: 1px solid #3b3b3b; }
    .doctor-text { color: #4DA3FF; font-size: 18px; font-weight: 500; }
    </style>
""", unsafe_allow_html=True)

# Sidebar Inputs
with st.sidebar:
    st.title("🩺 Medical Input")
    uploaded_img = st.file_uploader("Upload Medical Image", type=['jpg', 'png', 'jpeg'])
    audio_data = st.audio_input("Record Patient Question")
    process_btn = st.button("Start Consultation", use_container_width=True)

# Main Dashboard
st.title("👨‍⚕️ AI Doctor Vision & Voice")

if process_btn and uploaded_img and audio_data:
    with st.status("Analyzing...", expanded=True) as status:
        # Save files temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as t_audio:
            t_audio.write(audio_data.read())
            a_path = t_audio.name
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as t_img:
            t_img.write(uploaded_img.read())
            i_path = t_img.name

        # Process
        st.write("Transcribing audio...")
        patient_text = transcribe_with_groq(os.getenv("GROQ_API_KEY"), a_path)

        st.write("Analyzing image...")
        prompt = f"Act as a doctor. Patient asks: {patient_text}. Respond in one concise paragraph."
        dr_response = analyze_image_with_query(prompt, encode_image(i_path), "meta-llama/llama-4-scout-17b-16e-instruct")

        st.write("Generating voice...")
        voice_res = text_to_speech_with_gtts(dr_response, "dr_output.mp3")
        status.update(label="Complete!", state="complete")

    # Display Results
    col1, col2 = st.columns(2)
    with col1:
        st.image(uploaded_img, caption="Patient Image", use_container_width=True)
    with col2:
        st.subheader("Doctor's Report")
        st.markdown(f"<div class='report-box'><p class='doctor-text'>{dr_response}</p></div>", unsafe_allow_html=True)
        st.audio(voice_res)
        st.write(f"**Transcription:** {patient_text}")
    
    # Clean up
    os.remove(a_path)
    os.remove(i_path)
else:
    st.info("👈 Please record audio and upload an image in the sidebar to start.")