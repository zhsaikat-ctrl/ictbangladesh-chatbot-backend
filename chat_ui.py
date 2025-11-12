import streamlit as st
import requests
from datetime import datetime

# ==============================
# 🔧 Configuration
# ==============================
st.set_page_config(page_title="ICTBangladesh Chatbot", page_icon="💬", layout="centered")

CHAT_API = "http://127.0.0.1:8000/api/chat"
UPLOAD_API = "http://127.0.0.1:8000/api/upload"

st.markdown("""
<style>
    body { background-color: #f8f9fc; font-family: "Inter", sans-serif; }
    .chat-container { max-width: 700px; margin: auto; }
    .chat-bubble-user {
        background-color: #DCF8C6; color: #000; padding: 10px 14px;
        border-radius: 18px; margin: 5px 0; width: fit-content;
        align-self: flex-end; box-shadow: 0px 1px 3px rgba(0,0,0,0.1);
    }
    .chat-bubble-bot {
        background-color: #fff; color: #000; padding: 10px 14px;
        border-radius: 18px; margin: 5px 0; width: fit-content;
        align-self: flex-start; box-shadow: 0px 1px 3px rgba(0,0,0,0.1);
    }
    .timestamp { font-size: 10px; color: gray; text-align: right; margin-top: -5px; }
    .upload-section {
        background-color: #fff; border-radius: 12px; padding: 20px;
        box-shadow: 0px 2px 6px rgba(0,0,0,0.1); margin-bottom: 20px;
    }
    .stButton>button {
        width: 100%; background-color: #4F46E5; color: white;
        border-radius: 12px; padding: 10px 0; font-weight: bold;
        border: none;
    }
    .stButton>button:hover { background-color: #4338CA; }
</style>
""", unsafe_allow_html=True)

# ==============================
# 🧠 Header
# ==============================
st.markdown(
    "<h2 style='text-align:center;'>💬 ICTBangladesh Chatbot</h2>"
    "<p style='text-align:center;color:gray;'>Powered by FastAPI + Ollama + PostgreSQL</p>",
    unsafe_allow_html=True
)

# ==============================
# 🗂️ File Upload Section
# ==============================
st.markdown("<div class='upload-section'>", unsafe_allow_html=True)
st.subheader("📂 ডকুমেন্ট আপলোড করো")

uploaded_files = st.file_uploader("এক বা একাধিক ফাইল বেছে নাও (PDF / DOCX)", accept_multiple_files=True)

if uploaded_files and st.button("🚀 আপলোড শুরু করো"):
    with st.spinner("আপলোড হচ্ছে... এবং এমবেডিং তৈরি হচ্ছে..."):
        files_to_send = [("files", (f.name, f.read(), f"type/{f.name.split('.')[-1]}")) for f in uploaded_files]
        try:
            res = requests.post(UPLOAD_API, files=files_to_send)
            if res.status_code == 200:
                st.success("✅ ডকুমেন্ট সফলভাবে আপলোড হয়েছে এবং PostgreSQL এ সংরক্ষিত!")
            else:
                st.error(f"❌ সার্ভার ত্রুটি: {res.status_code}")
        except Exception as e:
            st.error(f"🚫 আপলোড ব্যর্থ: {e}")
st.markdown("</div>", unsafe_allow_html=True)

# ==============================
# 💬 Chat Section
# ==============================
st.subheader("🤖 চ্যাট করো")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

chat_container = st.container()
with chat_container:
    for msg in st.session_state["messages"]:
        if msg["sender"] == "user":
            st.markdown(f"<div class='chat-bubble-user'>{msg['text']}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='chat-bubble-bot'>{msg['text']}</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='timestamp'>{msg['time']}</div>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input("তোমার প্রশ্ন লিখো...", "", label_visibility="collapsed")
    submitted = st.form_submit_button("✉️ পাঠাও")

if submitted and user_input:
    # ইউজারের মেসেজ দেখাও
    st.session_state["messages"].append({
        "sender": "user",
        "text": user_input,
        "time": datetime.now().strftime("%H:%M")
    })

    # সার্ভারে পাঠাও
    with st.spinner("🤔 চিন্তা করা হচ্ছে..."):
        try:
            res = requests.post(CHAT_API, json={"message": user_input, "session_id": "demo"})
            if res.status_code == 200:
                reply = res.json().get("response", "⚠️ কোনো উত্তর পাওয়া যায়নি।")
            else:
                reply = f"❌ সার্ভার ত্রুটি: {res.status_code}"
        except Exception as e:
            reply = f"🚫 সংযোগ ব্যর্থ: {e}"

    # বটের উত্তর দেখাও
    st.session_state["messages"].append({
        "sender": "bot",
        "text": reply,
        "time": datetime.now().strftime("%H:%M")
    })

    st.rerun()

# ==============================
# 📢 Footer
# ==============================
st.markdown(
    "<hr><p style='text-align:center;color:gray;'>© 2025 ICTBangladesh | Developed with ❤️ using FastAPI & Streamlit</p>",
    unsafe_allow_html=True
)
