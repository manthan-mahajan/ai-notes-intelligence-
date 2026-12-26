AI Notes Intelligence

An AI-powered PDF learning assistant built using Python, Streamlit, and Google Gemini.

Convert your PDF notes into intelligent question-answering, concise summaries, and multiple-choice questions with page references.

Features

- PDF text extraction using PyPDF
- AI-powered question answering
- Page-based answer references
- Automatic PDF summarization
- Multiple-choice question generation
- Interactive Streamlit interface
- Google Gemini API integration

Tech Stack

- Python
- Streamlit
- Google Gemini API
- PyPDF
- Python-dotenv

Project Structure

ai-notes-intelligence/
│
├── project.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example

Installation

1. Clone the repository

git clone https://github.com/manthan-mahajan/ai-notes-intelligence-.git
cd ai-notes-intelligence-

2. Install dependencies

pip install -r requirements.txt

3. Configure environment variables

Create a ".env" file and add:

GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-2.5-flash

Never upload your actual API key to GitHub.

4. Run the application

streamlit run project.py

Future Improvements

- Advanced PDF processing
- Improved answer accuracy
- Chat history
- Support for multiple PDF documents
- Better user interface

Author

Manthan Mahajan

BSc Data Science Student | Python | AI | Data Analytics

GitHub: https://github.com/manthan-mahajan

License

This project is licensed under the MIT License.
