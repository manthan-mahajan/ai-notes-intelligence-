import os
import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader
from google import genai
from google.genai import types

load_dotenv()

st.set_page_config(page_title="AI Notes Intelligence", page_icon="📚", layout="wide")
st.title("📚 AI Notes Intelligence")
st.caption("Upload a PDF, ask questions, create summaries and generate MCQs.")

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.warning("Add your Gemini API key to the .env file to use AI features.")
    st.code("GEMINI_API_KEY=your_api_key_here")
    st.stop()

client = genai.Client(api_key=api_key)
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

def extract_pages(uploaded_file):
    reader = PdfReader(uploaded_file)
    pages = []
    for page_num, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if text.strip():
            pages.append({"page": page_num, "text": text})
    return pages

def make_context(pages, question="", limit=8):
    # Lightweight keyword ranking keeps the starter project easy to understand.
    words = {w.lower().strip(".,!?;:()[]{}") for w in question.split() if len(w) > 2}
    scored = []
    for item in pages:
        content_words = item["text"].lower()
        score = sum(content_words.count(w) for w in words)
        scored.append((score, item))
    scored.sort(key=lambda x: x[0], reverse=True)
    chosen = [item for _, item in scored[:limit]]
    chosen.sort(key=lambda x: x["page"])
    return "\n\n".join(f"[PAGE {p['page']}]\n{p['text']}" for p in chosen)

def ask_ai(prompt):
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0.2)
    )
    return response.text or "The AI did not return text. Please try again."

if "pages" not in st.session_state:
    st.session_state.pages = []
if "chat" not in st.session_state:
    st.session_state.chat = []

uploaded = st.file_uploader("Upload your PDF notes", type=["pdf"])
if uploaded:
    try:
        pages = extract_pages(uploaded)
        if not pages:
            st.error("No selectable text found. This may be a scanned PDF; OCR is not included in this starter version.")
        else:
            st.session_state.pages = pages
            st.success(f"Loaded {len(pages)} pages containing text.")
    except Exception as e:
        st.error(f"Could not read the PDF: {e}")

if st.session_state.pages:
    tab_chat, tab_summary, tab_quiz = st.tabs(["💬 Ask PDF", "📝 Summary", "🧠 Generate MCQs"])

    with tab_chat:
        st.subheader("Ask questions from your notes")
        for role, message in st.session_state.chat:
            with st.chat_message(role):
                st.markdown(message)
        question = st.chat_input("Ask something about your PDF...")
        if question:
            context = make_context(st.session_state.pages, question)
            prompt = f"""Answer the question using ONLY the PDF excerpts below.
If the answer is not present, say that the PDF does not provide enough information.
Cite relevant page numbers like (Page 2). Do not invent facts.

PDF EXCERPTS:
{context}

QUESTION: {question}"""
            with st.chat_message("user"):
                st.markdown(question)
            with st.chat_message("assistant"):
                with st.spinner("Reading your notes..."):
                    answer = ask_ai(prompt)
                st.markdown(answer)
            st.session_state.chat.extend([("user", question), ("assistant", answer)])

    with tab_summary:
        st.subheader("Generate a summary")
        if st.button("Create summary", type="primary"):
            context = make_context(st.session_state.pages, "main topics definitions important points summary", limit=12)
            with st.spinner("Summarizing PDF..."):
                result = ask_ai(
                    "Summarize these PDF excerpts in simple, clear bullet points. Preserve key terms and cite page numbers. "
                    "Do not add information not present in the excerpts.\n\n" + context
                )
            st.markdown(result)

    with tab_quiz:
        st.subheader("Generate multiple-choice questions")
        count = st.slider("Number of questions", 3, 10, 5)
        if st.button("Generate MCQs", type="primary"):
            context = make_context(st.session_state.pages, "definitions concepts examples key facts", limit=12)
            with st.spinner("Creating questions..."):
                result = ask_ai(
                    f"Create {count} multiple-choice questions from these PDF excerpts. "
                    "For each, provide four options (A-D), the correct answer, and a one-sentence explanation. "
                    "Use only the excerpts. Keep the questions clear.\n\n" + context
                )
            st.markdown(result)
else:
    st.info("Upload a text-based PDF to get started.")
    st.markdown("**Included:** PDF text extraction, AI Q&A, summaries, MCQ generation and page citations.")
