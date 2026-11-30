
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).parent / "src" / "retrival")
)

import streamlit as st
from answer_generator import generate_answer
from embeddings import generate_embedding
from vector_store import store_email


st.set_page_config(
    page_title="MailMind AI",
    page_icon="📧",
    layout="wide"
)


# ---------- CUSTOM DESIGN ----------
st.markdown("""
<style>

.stApp {
    background-color: var(--background-color);
    color: var(--text-color);
}

[data-testid="stSidebar"] {
    background-color: var(--secondary-background-color);
}

[data-testid="stSidebar"] * {
    color: var(--text-color);
}

.block-container {
    background: transparent;
}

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

h1, h2, h3, h4, p, label {
    color: var(--text-color);
}

.stTextInput input {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border: 1px solid var(--primary-color);
}

.stChatInput textarea {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
}

.stButton button {
    background-color: var(--primary-color);
    color: white;
    border: none;
    border-radius: 10px;
}

[data-testid="stChatMessage"] {
    background-color: var(--secondary-background-color);
    border-radius: 14px;
    border: 1px solid var(--secondary-background-color);
}

/* Compact assistant response text */
[data-testid="stChatMessage"] h1 {
    font-size: 1.25rem !important;
}

[data-testid="stChatMessage"] h2 {
    font-size: 1.1rem !important;
}

[data-testid="stChatMessage"] h3 {
    font-size: 1rem !important;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {
    font-size: 0.92rem !important;
    line-height: 1.5 !important;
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
        <p>Retrieval backend connected</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="metric-card">
        <p>🔍 SEARCH</p>
        <h2>Active</h2>
        <p>Hybrid email search</p>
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

    # Display conversation history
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

        try:
            # Store sample emails in local database
            for index, email in enumerate(emails):

                email_text = (
                    f"Subject: {email.get('subject', 'No Subject')}\n"
                    f"Sender: {email.get('sender', 'Unknown')}\n"
                    f"Email Content: {email.get('body', '')}"
                )

                metadata = {
                    "thread_id": str(email.get("thread_id", index)),
                    "sender": str(email.get("sender", "Unknown")),
                    "subject": str(email.get("subject", "No Subject")),
                    "timestamp": str(
                        email.get(
                            "timestamp",
                            email.get("date", "Not specified")
                        )
                    )
                }

                store_email(
                    f"sample_{index}",
                    email_text,
                    generate_embedding(email_text),
                    metadata
                )

            # Generate answer using retrieval backend
            answer = generate_answer(question)

            answer = answer.replace(
                "===== OFFICIAL EMAIL INTELLIGENCE =====",
                "### 📩 Email Search Results"
            )

            answer = answer.replace(
                "===== RELEVANT EMAIL INFORMATION =====",
                "### Relevant Emails"
            )

            answer = answer.replace(
                "===== DECISION SUMMARY =====",
                "### Decision Summary"
            )

            answer = answer.replace(
                "===== SOURCE CITATIONS =====",
                "### Sources"
            )

        except Exception as e:
            answer = f"Something went wrong: {e}"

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
