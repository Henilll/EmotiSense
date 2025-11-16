import streamlit as st
import time
from datetime import datetime

st.set_page_config(page_title="EmotiSense", page_icon="🧠", layout="wide")

# ---------------------------------------------------------
# CSS (Animations, Chat Bubbles, Glass UI)
# ---------------------------------------------------------
st.markdown("""
<style>

:root {
    --bg: #0d0d0d;
    --text: white;
    --glass: rgba(255,255,255,0.06);
    --bubble: rgba(255,255,255,0.12);
}

body {
    background: var(--bg) !important;
    color: var(--text) !important;
}

.big-title {
    font-size: 48px;
    font-weight: 900;
    text-align: center;
    background: linear-gradient(90deg,#a56eff,#6d28d9);
    -webkit-background-clip: text;
    color: transparent;
}



/* User bubble */
.chat-bubble {
    background: var(--bubble);
    padding: 12px 18px;
    border-radius: 15px;
    margin-top: 15px;
    animation: chatSlide 0.45s ease-out;
}

/* AI typing bubble */
.ai-bubble {
    background: rgba(62, 157, 255, 0.16);
    padding: 12px 18px;
    border-radius: 15px;
    margin-top: 12px;
    animation: fadeIn 0.5s ease-out;
}

/* Emotion result bubble */
.result {
    font-size: 20px;
    background: #162b16;
    color: #d4ffd9;
    padding: 18px;
    border-radius: 14px;
    margin-top: 18px;
    animation: fadeInScale 0.5s ease-out;
}

/* Emoji animation */
.emoji-animate {
    display: inline-block;
    animation: emojiPop 0.4s ease-out;
}

/* Sidebar history */
.sidebar-item {
    padding: 10px;
    background: var(--bubble);
    margin-bottom: 10px;
    border-radius: 10px;
    animation: sidebarSlide 0.5s ease-out;
}

/* Animations */
@keyframes fadeIn { from {opacity:0;} to {opacity:1;} }
@keyframes fadeInScale { from {opacity:0; transform:scale(0.9);} to {opacity:1; transform:scale(1);} }
@keyframes chatSlide { from {opacity:0; transform:translateX(-20px);} to {opacity:1; transform:translateX(0);} }
@keyframes emojiPop { from {transform:scale(0.3);} to {transform:scale(1);} }
@keyframes sidebarSlide { from {opacity:0; transform:translateX(20px);} to {opacity:1; transform:translateX(0);} }

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Sidebar History
# ---------------------------------------------------------
st.sidebar.title("📜 History")

if "history" not in st.session_state:
    st.session_state.history = []

for item in reversed(st.session_state.history):
    st.sidebar.markdown(
        f"""
        <div class="sidebar-item">
            <b>{item['emotion']}</b> — {item['time']}<br>
            <small>{item['text'][:40]}...</small>
        </div>
        """,
        unsafe_allow_html=True
    )

# ---------------------------------------------------------
# Emotion Detection Logic
# ---------------------------------------------------------
emotion_map = {
    "Happy": ("😊", ["happy", "joy", "excited", "great"]),
    "Sad": ("😢", ["sad", "down", "unhappy", "cry"]),
    "Angry": ("😡", ["angry", "mad", "furious"]),
    "Fear": ("😨", ["scared", "fear", "afraid"]),
    "Surprise": ("😲", ["wow", "unexpected"]),
    "Love": ("❤️", ["love", "adore", "care"]),
    "Neutral": ("🙂", [])
}

def detect_emotion(text):
    text = text.lower()
    for emo, info in emotion_map.items():
        for w in info[1]:
            if w in text:
                return emo
    return "Neutral"

# ---------------------------------------------------------
# AI Typing Animation
# ---------------------------------------------------------
def ai_typing(text, delay=0.03):
    result = st.empty()
    displayed = ""
    for char in text:
        displayed += char
        time.sleep(delay)
        result.markdown(f"<div class='ai-bubble'>{displayed}▌</div>", unsafe_allow_html=True)
    result.markdown(f"<div class='ai-bubble'>{displayed}</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# Main UI
# ---------------------------------------------------------
st.markdown("<h1 class='big-title'>🔮 EmotiSense</h1>", unsafe_allow_html=True)

st.markdown("<div style='display:flex; justify-content:center;'>", unsafe_allow_html=True)
st.markdown("<div class='glass'>", unsafe_allow_html=True)

st.subheader("💬 Enter your text")

user_input = st.text_area("", placeholder="Type something...", key="input_msg")

# ---------------------------------------------------------
# Button Logic
# ---------------------------------------------------------
if st.button("🔍 Analyze Emotion"):
    if not user_input.strip():
        st.warning("Type something first!")
    else:
        # User chat bubble
        st.markdown(f"<div class='chat-bubble'>You: {user_input}</div>", unsafe_allow_html=True)

        # Thinking...
        with st.spinner("Thinking..."):
            time.sleep(0.7)
            emotion = detect_emotion(user_input)
            emoji = emotion_map[emotion][0]

        # AI typing animation
        ai_typing("Analyzing your emotional tone...")

        # Final result bubble
        st.markdown(
            f"""
            <div class="result">
                🧠 <b>Emotion Detected:</b> 
                <span class="emoji-animate">{emoji}</span> {emotion}
            </div>
            """,
            unsafe_allow_html=True
        )

        # ---------------------------------------------------------
        # ADD HISTORY (NO DUPLICATES)
        # ---------------------------------------------------------
        if not any(
            item["text"] == user_input and item["emotion"] == emotion
            for item in st.session_state.history
        ):
            st.session_state.history.append({
                "text": user_input,
                "emotion": emotion,
                "time": datetime.now().strftime("%I:%M %p")
            })

st.markdown("</div></div>", unsafe_allow_html=True)
