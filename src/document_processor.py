import PyPDF2
import re

def extract_text_from_pdf(pdf_path):
    """Extract text from PDF file"""
    text = ""
    with open(pdf_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text

def clean_text(text):
    """Clean extracted text"""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    # Remove special characters if needed
    text = re.sub(r'[^\w\s\.\,\?\!]', '', text)
    return text.strip()

# Usage
if __name__ == "__main__":
    raw_text = extract_text_from_pdf("data/hr_policy.pdf")
    clean_text = clean_text(raw_text)
    
    # Save to file
    with open("data/processed_text.txt", 'w', encoding='utf-8') as f:
        f.write(clean_text)
    print(f"Extracted {len(clean_text)} characters")
