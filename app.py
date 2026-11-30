
import streamlit as st

st.set_page_config(
    page_title="MailMind AI",
    page_icon="📧",
    layout="wide"
)

# ---------- CUSTOM DESIGN ----------
st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: var(--background-color);
    color: var(--text-color);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: var(--secondary-background-color);
}

[data-testid="stSidebar"] * {
    color: var(--text-color);
}

/* Main container */
.block-container {
    background: transparent;
}

/* Hero section */
.hero {
    background: linear-gradient(120deg, #25234D, #51418E);
    border: 1px solid #51418E;
    padding: 32px;
    border-radius: 22px;
    color: white;
}

.hero h1 {
    color: white !important;
}

.hero p {
    color: #DAD5F8 !important;
}

/* Dashboard cards */
.metric-card, .email-card {
    background-color: var(--secondary-background-color);
    border: 1px solid var(--secondary-background-color);
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 12px;
    color: var(--text-color);
}

.metric-card h2,
.email-card h4 {
    color: var(--primary-color);
}

.metric-card p,
.email-card p {
    color: var(--text-color);
}

/* Headings and text */
h1, h2, h3, h4, p, label {
    color: var(--text-color);
}

/* Text input */
.stTextInput input {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border: 1px solid var(--primary-color);
}

/* Chat input */
.stChatInput textarea {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
}

/* Buttons */
.stButton button {
    background-color: var(--primary-color);
    color: white;
    border: none;
    border-radius: 10px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: var(--secondary-background-color);
    border-radius: 14px;
    border: 1px solid var(--secondary-background-color);
}

</style>
""", unsafe_allow_html=True)


# ---------- SAMPLE DATA ----------
emails = [
    {
        "subject": "Assignment Submission",
        "sender": "Professor Sharma",
        "date": "29 November 2026",
        "body": "Submit your Python assignment by Monday."
    },
    {
        "subject": "Internal Examination",
        "sender": "College Admin",
        "date": "28 November 2026",
        "body": "Mid evaluation will be held on 1 December."
    },
    {
        "subject": "Project Meeting",
        "sender": "Project Coordinator",
        "date": "27 November 2026",
        "body": "Discuss your project progress with your team."
    }
]


# ---------- SIDEBAR ----------
st.sidebar.markdown("# 📧 MailMind AI")
st.sidebar.caption("EMAIL INTELLIGENCE")

page = st.sidebar.radio(
    "NAVIGATION",
    ["Dashboard", "AI Assistant", "About"]
)

st.sidebar.divider()
st.sidebar.caption("✨ Your smart email companion")


# ---------- DASHBOARD ----------
if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to MailMind AI 👋</h1>
        <p>Your intelligent college email assistant.
        Find important information without searching
        through hundreds of emails.</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="metric-card">
        <p>📩 SAMPLE EMAILS</p>
        <h2>03</h2>
        <p>Available in demo</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="metric-card">
        <p>🤖 ASSISTANT</p>
        <h2>Ready</h2>
        <p>Demo search active</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="metric-card">
        <p>🔍 SEARCH</p>
        <h2>Active</h2>
        <p>Keyword-based search</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.subheader("📬 Recent Emails")

    for email in emails:
        st.markdown(f"""
        <div class="email-card">
            <h4>✉️ {email['subject']}</h4>
            <p>👤 {email['sender']} · {email['date']}</p>
            <p>{email['body']}</p>
        </div>
        """, unsafe_allow_html=True)


# ---------- AI ASSISTANT ----------
elif page == "AI Assistant":

    st.markdown("""
    <div class="hero">
        <h1>🤖 AI Email Assistant</h1>
        <p>Ask questions and find information
        from your college emails.</p>
    </div>
    """, unsafe_allow_html=True)

    if "history" not in st.session_state:
        st.session_state.history = []

    col1, col2 = st.columns([5, 1])

    with col1:
        st.subheader("Your Conversation")

    with col2:
        if st.button("🗑️ Clear"):
            st.session_state.history = []
            st.rerun()

    for message in st.session_state.history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input(
        "Ask something about your college emails..."
    )

    if question:

        st.session_state.history.append({
            "role": "user",
            "content": question
        })

        results = [
            email for email in emails
            if any(
                word.lower() in (
                    email["subject"] + " " +
                    email["body"] + " " +
                    email["sender"]
                ).lower()
                for word in question.split()
                if len(word) > 2
            )
        ]

        if results:
            answer = "Here is what I found in your emails:\n\n"

            for email in results:
                answer += (
                    "**📌 " + email["subject"] + "**\n\n"
                    + "👤 " + email["sender"] + "\n\n"
                    + email["body"] + "\n\n"
                )
        else:
            answer = "I couldn't find a matching email in the sample data."

        st.session_state.history.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()


# ---------- ABOUT ----------
elif page == "About":

    st.markdown("""
    <div class="hero">
        <h1>About MailMind AI</h1>
        <p>Making college email management smarter.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("🎯 Project Objective")

    st.write("""
    College Email AI Assistant is designed to help
    students search, organize and retrieve important
    information from college emails.
    """)

    st.subheader("✨ Main Features")

    st.write("""
    - Smart email search
    - AI assistant interface
    - Email information retrieval
    - Conversation history
    - User-friendly dashboard
    """)

    st.info("Developed as a college project.")
