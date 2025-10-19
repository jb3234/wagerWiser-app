import streamlit as st
from datetime import datetime
from chatbot_backend import get_chat_response

# assigns each sport a different color for the sidebar and bg
sports = {
    "NFL": {"icon": "🏈", "hue": 120},
    "NBA": {"icon": "🏀", "hue": 0},
    "MLB": {"icon": "⚾", "hue": 210}
}

# sidebar lets user select sport
st.sidebar.title("Select a sport!")
selected_sport = st.sidebar.selectbox("Sport:", list(sports.keys()))

# gradient colors
hue = sports[selected_sport]["hue"]
sat = 50
bg_gradient = f"linear-gradient(hsl({hue},{sat}%,15%), hsl({hue},{sat}%,25%))"
sidebar_gradient = f"linear-gradient(hsl({hue},{sat}%,20%), hsl({hue},{sat}%,30%))"

# styling
st.markdown(
    f"""
    <style>
        .stApp {{
            background: {bg_gradient};
        }}
        [data-testid="stSidebar"] > div:first-child {{
            background: {sidebar_gradient};
        }}
        .stTextInput>div>div>input {{
            background: linear-gradient(to right, #1f1f1f, #2c2c2c);
            border: 1px solid #444;
            color: #fff;
            border-radius: 12px;
            padding: 10px;
            font-size: 16px;
            transition: all 0.2s ease;
        }}
        .stTextInput>div>div>input:focus {{
            border-color: #888;
            box-shadow: 0 0 8px #555 inset;
        }}
        .stButton>button {{
            background-color: #555;
            color: #fff;
            border-radius: 6px;
            padding: 5px 10px;
        }}
    </style>
    """,
    unsafe_allow_html=True
)

st.title(f"BetBuddy {sports[selected_sport]['icon']}")
st.write(f"Today's Date: {datetime.now().strftime('%b %d, %Y')}")

# initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# display chat history
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# user input
chat_input = st.chat_input(f"Ask about {selected_sport} games:")

if chat_input:
    st.session_state.messages.append({"role": "user", "content": chat_input})
    st.chat_message("user").write(chat_input)

    with st.spinner("Analyzing sports data..."):
        bot_reply = get_chat_response(st.session_state.messages)

    st.chat_message("assistant").write(bot_reply)
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})

# upcoming games placeholder
st.subheader("Upcoming Games:")
st.write(f"Here would be the upcoming {selected_sport} games if you want to add that later!")
