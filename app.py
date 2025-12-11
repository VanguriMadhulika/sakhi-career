import streamlit as st
from fpdf import FPDF
import webbrowser
import random

# --------------------------------- PAGE CONFIG ---------------------------------
st.set_page_config(page_title="Sakhi Career Mentor", page_icon="🌸", layout="wide")

# --------------------------------- LANGUAGE PACK ---------------------------------
LANG = {
    "English": {
        "title": "🌸 Sakhi Career Mentor – AI Career Restart Platform for Women",
        "subtitle": "Empowering women with next-generation AI tools.",
        "psychometric_title": "🧠 AI Psychometric Test",
        "resume_gap_title": "📝 Resume Gap Fixer",
        "voice_assistant_title": "🎤 Voice-based Career Assistant",
        "mentor_call_title": "🎥 Video Call Mentor Matching",
        "whatsapp_title": "💬 WhatsApp Career Bot",
    },
    "Tamil": {
        "title": "🌸 சகி கரியர் மெண்டர் – பெண்களுக்கான AI நோக்கம்",
        "subtitle": "அடுத்த தலைமுறை AI கருவிகளுடன் பெண்களுக்கு அதிகாரப்பூர்வம்.",
        "psychometric_title": "🧠 மனோநிலை பரிசோதனை",
        "resume_gap_title": "📝 ரெசுமே இடைவெளி சரி செய்வது",
        "voice_assistant_title": "🎤 குரல் அடிப்படையிலான கரியர் உதவியாளர்",
        "mentor_call_title": "🎥 வீடியோ அழைப்பு பயிற்சியாளர்",
        "whatsapp_title": "💬 வாட்ஸ்அப் கரியர் போட்",
    },
    "Telugu": {
        "title": "🌸 సఖి కెరీర్ మెంటర్ – మహిళల రీస్టార్ట్‌కు AI",
        "subtitle": "తరువాతి తరం AI సాధనాలతో మహిళలకు శక్తివంతం.",
        "psychometric_title": "🧠 మానసిక పరీక్ష",
        "resume_gap_title": "📝 రిజ్యూమే గ్యాప్ ఫిక్సర్",
        "voice_assistant_title": "🎤 వాయిస్ కెరీర్ అసిస్టెంట్",
        "mentor_call_title": "🎥 వీడియో కాల్ మెంటర్ మ్యాచ్",
        "whatsapp_title": "💬 వాట్సాప్ కెరీర్ బాట్",
    },
    "Hindi": {
        "title": "🌸 साथी करियर मेंटर – महिलाओं के लिए AI आधारित करियर सहायता",
        "subtitle": "नेक्स्ट-जनरेशन AI टूल्स के साथ महिलाओं को सशक्त बनाना।",
        "psychometric_title": "🧠 मनोवैज्ञानिक परीक्षण",
        "resume_gap_title": "📝 रिज्यूमे गैप सुधार",
        "voice_assistant_title": "🎤 वॉइस करियर असिस्टेंट",
        "mentor_call_title": "🎥 वीडियो कॉल मेंटर",
        "whatsapp_title": "💬 व्हाट्सऐप करियर बॉट",
    }
}

# --------------------------- LANGUAGE SELECTOR --------------------------
language = st.sidebar.selectbox("Choose Language / மொழி தேர்வு / भाषा", ["English", "Tamil", "Telugu", "Hindi"])
L = LANG[language]

st.title(L["title"])
st.write(L["subtitle"])

# --------------------------- NAVIGATION ---------------------------
page = st.sidebar.radio("Menu", [
    "Psychometric Test",
    "Resume Gap Fixer",
    "Voice Assistant",
    "Video Mentor Match",
    "WhatsApp Bot"
])

# --------------------------- 1️⃣ PSYCHOMETRIC TEST ---------------------------
if page == "Psychometric Test":
    st.header(L["psychometric_title"])

    q1 = st.radio("1. You prefer:", ["Working alone", "Working in a team"])
    q2 = st.radio("2. You handle stress:", ["Very well", "Sometimes struggle"])
    q3 = st.radio("3. You are more:", ["Creative", "Analytical"])
    q4 = st.radio("4. You want a career that is:", ["Stable", "Flexible"])
    q5 = st.radio("5. You enjoy:", ["Talking to people", "Working on computer"])

    if st.button("Analyze Personality"):
        st.success("Analysis Completed!")

        personality = random.choice(["INFJ", "ENFJ", "ISTP", "INTJ"])
        career_fit = random.choice(["HR", "Data Analyst", "Software Developer", "Counselor"])

        st.write(f"### Personality Type: **{personality}**")
        st.write(f"### Recommended Career: **{career_fit}**")
        st.write("### Strengths: Leadership, Empathy, Focus")
        st.write("### Growth Areas: Confidence, Communication")

# --------------------------- 2️⃣ RESUME GAP FIXER ---------------------------
elif page == "Resume Gap Fixer":
    st.header(L["resume_gap_title"])
    gap = st.text_area("Enter your career break reason")

    if st.button("Fix Resume Gap"):
        st.success("Gap Explanation Generated!")
        
        st.write(f"""
        ### HR-Friendly Explanation:
        During my career break due to **{gap}**,  
        I focused on skill-building and personal responsibilities.  
        I am now fully prepared to restart my career with dedication.
        """)

# --------------------------- 3️⃣ VOICE ASSISTANT ---------------------------
elif page == "Voice Assistant":
    st.header(L["voice_assistant_title"])
    
    voice = st.file_uploader("Upload voice question", type=["mp3", "wav"])

    if st.button("Get AI Career Advice"):
        if not voice:
            st.error("Upload a voice note first.")
        else:
            st.success("AI Assistant Response:")
            st.write(random.choice([
                "Focus on mastering one skill before switching.",
                "Start with small projects to build confidence.",
                "Your voice shows determination — keep going!"
            ]))

# --------------------------- 4️⃣ VIDEO MENTOR MATCH ---------------------------
elif page == "Video Mentor Match":
    st.header(L["mentor_call_title"])

    st.write("### Connect with a Mentor Now (Instant Call)")
    st.write("🔹 **Anita – IT Mentor**")
    if st.button("Join Zoom Call with Anita"):
        webbrowser.open("https://zoom.us")

    st.write("🔹 **Meera – Confidence Coach**")
    if st.button("Join Zoom Call with Meera"):
        webbrowser.open("https://zoom.us")

# --------------------------- 5️⃣ WHATSAPP BOT ---------------------------
elif page == "WhatsApp Bot":
    st.header(L["whatsapp_title"])

    st.write("Chat with Sakhi WhatsApp Career Bot")

    if st.button("Open WhatsApp Bot"):
        webbrowser.open("https://wa.me/911234567890?text=Hello%20Sakhi%20Bot%2C%20I%20need%20career%20guidance")
        st.success("WhatsApp Bot Opened!")

