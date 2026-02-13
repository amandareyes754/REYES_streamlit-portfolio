import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Amanda Reyes | Portfolio",
    page_icon="🌸",
    layout="wide"
)

st.markdown("""
<style>
    .stApp {
        background-color: #ffffff;
    }

    h1, h2, h3 {
        color: #e75480;
    }

    .stButton>button {
        background-color: #ffb6c1;
        color: black;
        border-radius: 10px;
        height: 3em;
        width: 100%;
    }

    .stTextInput>div>div>input {
        border: 2px solid #ffb6c1;
    }

    .stTextArea textarea {
        border: 2px solid #ffb6c1;
    }

    .stSidebar {
        background-color: #ffe4ec;
    }

</style>
""", unsafe_allow_html=True)


st.sidebar.title("🌸 Navigation")
menu = st.sidebar.radio(
    "Go to",
    ["Home", "About Me", "Skills", "Projects", "Gallery", "Contact"]
)

st.sidebar.markdown("---")
st.sidebar.info("Built with 💗 using Streamlit")

if menu == "Home":
    st.title("Amanda Reyes 🌸")
    st.subheader("Bachelor of Science in Information Technology")

    col1, col2 = st.columns([1,2])

    with col1:
        st.image("https://via.placeholder.com/250")

    with col2:
        st.write("""
        Welcome to my personal portfolio!  
        I am passionate about technology, web development, and building
        smart systems that solve real-world problems.
        """)

        st.metric("Current Projects", "3")
        st.progress(80)

    st.balloons()

elif menu == "About Me":
    st.header("About Me 💕")

    tabs = st.tabs(["Education", "Interests", "Fun Facts"])

    with tabs[0]:
        st.write("""
        🎓 Degree: BS Information Technology  
        🏫 Focus: Software Development & AI Systems  
        """)

    with tabs[1]:
        st.write("""
        💻 Web Development  
        📊 Data Analytics  
        🤖 Artificial Intelligence  
        """)

    with tabs[2]:
        st.write("🕺 I love dancing!")
        st.success("Creative + Technical = Perfect Combo ✨")

elif menu == "Skills":
    st.header("Technical Skills 💻")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Programming Languages")
        python_skill = st.slider("Python", 0, 100, 85)
        java_skill = st.slider("Java", 0, 100, 75)
        html_skill = st.slider("HTML/CSS", 0, 100, 90)

    with col2:
        st.subheader("Frameworks & Tools")
        st.checkbox("Streamlit")
        st.checkbox("Spring Boot")
        st.checkbox("Git & GitHub")
        st.checkbox("VS Code")

    data = pd.DataFrame({
        "Skill": ["Python", "Java", "HTML/CSS"],
        "Level": [python_skill, java_skill, html_skill]
    })

    st.bar_chart(data.set_index("Skill"))

elif menu == "Projects":
    st.header("My Projects 🚀")

    project = st.selectbox(
        "Select a Project",
        ["NutriSmart", "Web-Based Patuti Game", "Spring Boot Notification System"]
    )

    if project == "NutriSmart":
        st.subheader("NutriSmart 🥗")
        st.write("""
        A personalized nutrition application that provides customized
        meal plans, real-time dietary insights, and smart tracking.
        """)
        st.success("Includes fitness integration and smart recommendations!")

    elif project == "Web-Based Patuti Game":
        st.subheader("Patuti Game 🎮")
        st.write("""
        A browser-based game with character movement,
        bullets, life bar, and game over system.
        """)
        st.info("Built using HTML, CSS, JavaScript")

    else:
        st.subheader("Spring Boot CRUD System")
        st.write("""
        Implemented CRUD functionality for Notification entity
        with REST API integration.
        """)
        st.warning("Backend-focused system development")

elif menu == "Gallery":
    st.header("Gallery 📸")

    uploaded_file = st.file_uploader("Upload an Image", type=["png", "jpg", "jpeg"])

    if uploaded_file:
        st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)

elif menu == "Contact":
    st.header("Contact Me 💌")

    with st.form("contact_form"):
        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        message = st.text_area("Your Message")

        submit = st.form_submit_button("Send Message")

        if submit:
            if name and email and message:
                st.success("Message sent successfully! 🌸")
            else:
                st.error("Please fill in all fields.")

st.markdown("---")
st.caption("© 2026 Amanda Reyes | Built with Streamlit 💗")
