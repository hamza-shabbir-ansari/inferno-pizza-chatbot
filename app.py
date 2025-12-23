import streamlit as st
from chatbot import InfernoChatbot

if "bot" not in st.session_state:
    st.session_state.bot = InfernoChatbot()

st.set_page_config(
    page_title="Inferno Pizza",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded"
)

CUSTOM_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at top right, #450a0a, #1a0505, #0a0000);
        color: #f1f5f9;
    }

    footer {visibility: hidden;}
    header {background-color: transparent !important;}

    /* Modern Sidebar Styling */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f0000 0%, #2b0505 100%) !important;
        border-right: 2px solid #ef4444;
    }

    /* Sidebar Image Glow */
    [data-testid="stSidebar"] img {
        filter: drop-shadow(0 0 15px #f97316);
        border-radius: 50%;
        margin-bottom: 10px;
    }

    .main-title {
        font-size: 4rem;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(to bottom, #ffffff 0%, #f97316 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        filter: drop-shadow(0 0 10px rgba(249, 115, 22, 0.3));
        margin-top: 30px;
    }

    .subtitle {
        text-align: center;
        color: #94a3b8;
        margin-bottom: 3rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 2px;
        font-size: 0.8rem;
    }

    .chat-bubble {
        padding: 1rem 1.5rem;
        border-radius: 20px;
        margin-bottom: 10px;
        display: inline-block;
        max-width: 80%;
        backdrop-filter: blur(10px);
    }
    .user-bubble-container { text-align: right; width: 100%; }
    .user-bubble { background: rgba(249, 115, 22, 0.2); color: #fb923c; border: 1px solid rgba(251, 146, 60, 0.4); }
    .bot-bubble-container { text-align: left; width: 100%; }
    .bot-bubble { background: rgba(255, 255, 255, 0.05); color: #e2e8f0; border: 1px solid rgba(255, 255, 255, 0.1); }

    div[data-testid="stChatInput"] {
        border-radius: 15px;
        background-color: #1a0505 !important;
        border: 1px solid #450a0a !important;
    }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Redesigned Sidebar
with st.sidebar:
    st.markdown('<div style="text-align: center; padding-top: 20px;">'
                '<img src="https://cdn-icons-png.flaticon.com/512/3595/3595455.png" width="100">'
                '</div>', unsafe_allow_html=True) 
    
    st.markdown("<h2 style='color: white; text-align: center; font-weight: 800; margin-bottom: 0px;'>INFERNO PIZZA</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #f97316; text-align: center; font-size: 14px; letter-spacing: 1px;'>ORDER STATION</p>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)

    # Menu Preview with distinct icons
    st.markdown("<p style='color: white; font-size: 12px; font-weight: 600; margin-bottom: 10px;'>🔥 TRENDING NOW</p>", unsafe_allow_html=True)
    st.markdown("""
        <div style='padding-left: 10px; background: rgba(255, 255, 255, 0.03); padding: 10px; border-radius: 8px;'>
            <p style='color: #94a3b8; font-size: 14px; margin-bottom: 5px;'>🌶️ Blazing Beef Load</p>
            <p style='color: #94a3b8; font-size: 14px; margin-bottom: 5px;'>🌋 Cinder-Drift Ranch</p>
            <p style='color: #94a3b8; font-size: 14px; margin-bottom: 5px;'>⚡ Twin Torch Deal</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    if st.button("🔥 Reset Oven (Clear)", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Rest of the App Logic
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({"role": "assistant", "content": "Welcome to the heat. 🔥 I'm Paulo. Ready to get something smoking hot delivered?"})

st.markdown('<div class="main-title">Inferno Pizza</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Hand-Tossed Fire • Fiery Vibes • Fast Delivery</div>', unsafe_allow_html=True)

for msg in st.session_state.messages:
    if msg["role"] == "system": continue
    if msg["role"] == "user":
        st.markdown(f'<div class="user-bubble-container"><div class="chat-bubble user-bubble">{msg["content"]}</div></div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="bot-bubble-container"><div class="chat-bubble bot-bubble">{msg["content"]}</div></div>', unsafe_allow_html=True)

if prompt := st.chat_input("Order your fiery pizza here..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.spinner("Paulo is stoking the fire..."):
        try:
            full_response = ""
            for chunk in st.session_state.bot.chat_stream(st.session_state.messages):
                full_response += chunk
            st.session_state.messages.append({"role": "assistant", "content": full_response})
            st.rerun()
        except Exception as e:
            st.error(f"Error: {e}")