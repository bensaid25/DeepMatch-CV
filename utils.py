import PyPDF2
import re
import os
from datetime import datetime

def extract_text_from_pdf(pdf_file):
    """Extracts text from the CV."""
    text = ""
    try:
        reader = PyPDF2.PdfReader(pdf_file)
        for page in reader.pages:
            content = page.extract_text()
            if content:
                text += content + " "
        return text.strip()
    except Exception as e:
        return f"Error reading PDF: {e}"

def clean_text(text):
    """Normalizes text for processing."""
    text = text.lower()
    text = re.sub(r'[^a-z0-9+#.\s]', '', text)
    return re.sub(r'\s+', ' ', text).strip()

def get_dynamic_keywords(text):
    """Dynamically identifies technical keywords from any input text."""
    words = re.findall(r'\b[A-Za-z][A-Za-z0-9+#.]*\b', text)
    stop_words = {'and', 'the', 'with', 'for', 'this', 'that', 'your', 'from', 'about', 'will', 'must'}
    return set([w.lower() for w in words if w.lower() not in stop_words and len(w) > 1])

def generate_ai_feedback(score, matched, missing):
    """
    Generates natural, conversational phrases based on the match results.
    """
    phrases = []
    
    # 1. Positive Feedback (Matched Skills)
    if matched:
        top_matches = list(matched)[:3]
        match_str = ", ".join(top_matches)
        phrases.append(f"✅ **Your profile is good for {match_str}.** These skills are highly relevant to this specific job description.")
    
    # 2. Improvement Feedback (Missing Skills)
    if missing:
        top_missing = list(missing)[:2]
        missing_str = " and ".join(top_missing)
        phrases.append(f"💡 **You need to work on your {missing_str} skills.** Adding projects or certifications in these areas will significantly improve your match score.")
    
    # 3. Overall Strategic Advice
    if score >= 80:
        phrases.append("🚀 **Expert Tip:** You are an excellent fit! Ensure your portfolio links work so recruiters can see your code in action.")
    elif score >= 50:
        phrases.append("📈 **Expert Tip:** You're halfway there. Try to rewrite your experience section to explicitly use the 'Missing Keywords' mentioned above.")
    else:
        phrases.append("🚩 **Expert Tip:** This role seems outside your current core stack. Consider looking for roles that focus more on the skills you already have.")
        
    return phrases

def save_report_to_local(score, matched, missing, phrases):
    """Automatically saves the full analysis to a local 'Analysis_Reports' folder."""
    folder_name = "Analysis_Reports"
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
    
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    file_path = os.path.join(folder_name, f"Report_{timestamp}.txt")
    
    content = f"--- AI RESUME COACH REPORT ---\n"
    content += f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    content += f"Match Score: {score}%\n\n"
    content += "CONVERSATIONAL FEEDBACK:\n"
    for p in phrases:
        content += f"- {p}\n"
    content += f"\nMATCHED: {', '.join(matched)}\n"
    content += f"MISSING: {', '.join(missing)}\n"
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    return file_path