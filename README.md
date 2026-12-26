# AI Notes Intelligence

Turn PDF notes into grounded Q&A, summaries, and MCQs with page citations—built with Streamlit and Gemini for faster, lower-guesswork exam prep.

## Features
- PDF text extraction with `pypdf`
- Keyword-based page ranking
- Cited Q&A, bullet summaries, and MCQ generation

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
2. GEMINI_API_KEY=your_api_key_here
   GEMINI_MODEL=gemini-2.5-flash
3. streamlit run project.py
