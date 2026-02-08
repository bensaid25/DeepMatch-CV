
AI Career Coach & Resume Matcher

An intelligent assistant designed to bridge the gap between job seekers and their dream roles. This tool analyzes resumes against job descriptions to provide real-time, conversational coaching.


Features
- [cite_start]**Dynamic Analysis**: Automatically extracts technical keywords (Python, PHP, HTML, etc.) without a fixed skill bank[cite: 1, 33].
- [cite_start]**Conversational Feedback**: Provides human-like advice such as *"Your profile is good for HTML"* or *"You need to work on React"*[cite: 1, 33].
- **Automatic Logging**: Every analysis is saved to a local folder for tracking progress over time.
- [cite_start]**Smart Scoring**: Uses keyword intersection to provide a realistic match percentage[cite: 1, 33].


Tech Stack
- **Language**: Python
- **Frontend**: Streamlit
- **PDF Processing**: PyPDF2
- **Logic**: Dynamic Keyword Intersection & NLP cleaning


How to Run
1. Clone the repository.
2. Install requirements: `pip install -r requirements.txt`
3. Run the app: `streamlit run app.py`


Sample Result
[cite_start]When tested with a Web Developer JD, the system correctly identified **HTML, CSS, and PHP** from my ENSI student profile, resulting in an **83.33% match**[cite: 1, 17, 33].