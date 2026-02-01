import streamlit as st
import random
st.markdown("""
<style>
/* Sidebar background & font */
section[data-testid="stSidebar"] > div:first-child {
    background: linear-gradient(to bottom, #ffb6c1, #ff5f87);
    color: #ffffff;
    font-family: 'Comic Sans MS', cursive;
}
</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to bottom right, #ff5f87, #ffb6c1);
    font-family: 'Segoe UI', sans-serif;
    background-attachment: fixed;
}

/* DARKER & STRONG HEADINGS */
h1, h2, h3 {
    color: #ffffff;   /* White headings pop against vibrant bg */
    text-align: center;
    font-weight: 800;
    text-shadow: 2px 2px 6px rgba(0,0,0,0.3); /* subtle glow */
}

/* Text */
p {
    color: #ffffff;
    font-size: 18px;
}

/* Buttons */
div.stButton > button {
    background-color: #ff1f77;
    color: white;
    border-radius: 22px;
    padding: 10px 24px;
    font-size: 16px;
    border: none;
}

div.stButton > button:hover {
    background-color: #e6005c;
}

/* Card */
.card {
    background-color: rgba(255,255,255,0.85);  /* semi-transparent card */
    padding: 24px;
    border-radius: 22px;
    box-shadow: 0px 6px 18px rgba(0,0,0,0.15);
    margin-top: 20px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)


st.set_page_config(page_title="Our Love Space 💕", layout="centered")

# ---------- Sidebar Navigation ----------
st.sidebar.title("💖 Our Love Space")
page = st.sidebar.radio(
    "Navigate 💌",
    [
        "🏠 Home",
        "💌 Love Notes",
        "🌹 Reasons I Love You",
        "🕰️ Memory Lane",
        "🎁 Open When",
        "🎵 Our Song",
        "🌙 Good Night",
        "❤️ Valentine Message"
    ]
)

# ---------- Home ----------
if page == "🏠 Home":
    st.title("💖 Welcome to Our Love Space")
    st.write("A small place made with a lot of love, just for you 💕")
    st.write("Happy Valentine's Day 🌹")
    st.balloons()

# ---------- Love Notes ----------
elif page == "💌 Love Notes":
    st.title("💌 Love Notes")

    notes = [
        "You make my ordinary days feel special ✨",
        "You are my favorite part of every day 💖",
        "With you, everything feels easier 🤍",
        "You make me smile without trying 😊",
        "You are my comfort place 🌸"
    ]

    if st.button("Read a Love Note 💕"):
        st.success(random.choice(notes))

# ---------- Reasons I Love You ----------
elif page == "🌹 Reasons I Love You":
    st.title("🌹 Reasons I Love You")

    reasons = [
        "The way you care 🤍",
        "Your patience 🌸",
        "Your smile 😊",
        "The way you listen 💕",
        "How you make me feel safe ✨",
        "Just the way you are 💖"
    ]

    if st.button("Show a Reason 💌"):
        st.info(random.choice(reasons))

# ---------- Memory Lane ----------
elif page == "🕰️ Memory Lane":
    st.title("🕰️ Memory Lane")

    memory = st.selectbox(
        "Choose a memory 💭",
        ["First Chat 💬", "First Meet 🌸", "Favorite Moment 💕"]
    )

    if memory == "First Chat 💬":
        st.write("That simple conversation that became something special 🤍")

    elif memory == "First Meet 🌸":
        st.write("My heart knew it before I did 💖")

    elif memory == "Favorite Moment 💕":
        st.write("Every moment with you feels like my favorite one ✨")

# ---------- Open When ----------
elif page == "🎁 Open When":
    st.title("🎁 Open When…")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Open when you miss me 💕"):
            st.success("Distance doesn't change what I feel for you 🤍")

    with col2:
        if st.button("Open when you're sad 😔"):
            st.success("I'm always here for you, no matter what 💖")

    if st.button("Open on Valentine's Day ❤️"):
        st.balloons()
        st.success("You are loved more than you know 💝")
        # ---------- Our Song ----------
elif page == "🎵 Our Song":
    st.title("🎶 Our Love Song 💖")
    st.markdown("This song always reminds me of you 💕")

    # Option 1: YouTube embed
    st.video("https://www.youtube.com/watch?v=8SYPKQMW_2Q&list=RD8SYPKQMW_2Q&start_radio=1") 

    # Option 2: Local MP3 (optional)
    # audio_file = open("song.mp3", "rb")
    # audio_bytes = audio_file.read()
    # st.audio(audio_bytes, format="audio/mp3")

# ---------- Good Night ----------
elif page == "🌙 Good Night":
    st.title("🌙 Good Night")

    st.write("End your day with a soft smile 🤍")

    if st.button("Good Night Message 🌙"):
        st.success("Sleep peacefully, my favorite person 💖")

# ---------- Final Valentine Message ----------
elif page == "❤️ Valentine Message":
    st.title("❤️ My Valentine")

    st.write(
        "Thank you for being a part of my life.\n\n"
        "You mean more to me than words can explain.\n\n"
        "Happy Valentine's Day 💕"
    )

    st.write("— From Harshita 💖")