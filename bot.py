import json
import re
import requests
import wikipediaapi
from bs4 import BeautifulSoup
import PyPDF2
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --- PREPROCESSING & CLEANING ---
def clean(text):
    # Remove Table of Contents patterns (e.g., Introduction ....... 1)
    text = re.sub(r'([a-zA-Z\s]+)\.{3,}\s*\d+', ' ', text)
    # Remove citations [1], [2]
    text = re.sub(r'\[\d+\]', '', text)
    # Standardize whitespace
    return re.sub(r'\s+', ' ', text).strip()

# --- 1. DATA EXTRACTION & JSON CREATION ---
def create_and_save_corpus():
    print("Step 1: Fetching Cloud Computing data...")
    corpus = []

    # A. Wikipedia Extraction
    try:
        wiki = wikipediaapi.Wikipedia(user_agent="CloudBot/1.0", language='en')
        page = wiki.page("Cloud_computing")
        if page.exists():
            # Sub-content: Breaking Wikipedia into its actual sections
            sections = []
            for section in page.sections[:5]: # Get first 5 major sections
                if len(section.text) > 100:
                    sections.append({"title": section.title, "text": clean(section.text)})
            
            corpus.append({
                "source": "Wikipedia", 
                "main_topic": "Cloud Computing Overview",
                "sub_content": sections
            })
            print(" - Wikipedia data loaded.")
    except Exception as e: print(f" ! Wiki Error: {e}")

    # B. Blog Extraction (AWS)
    try:
        blog_url = "https://aws.amazon.com/what-is-cloud-computing/"
        res = requests.get(blog_url, timeout=10)
        soup = BeautifulSoup(res.content, 'html.parser')
        paragraphs = [clean(p.get_text()) for p in soup.find_all('p') if len(p.get_text()) > 50]
        
        corpus.append({
            "source": "AWS Blog", 
            "main_topic": "What is Cloud Computing",
            "sub_content": [{"title": "AWS Insights", "text": " ".join(paragraphs[:10])}]
        })
        print(" - Blog data loaded.")
    except Exception as e: print(f" ! Blog Error: {e}")

    # C. PDF Extraction (NIST/Local Document)
    pdf_path = "document.pdf"
    if os.path.exists(pdf_path):
        try:
            reader = PyPDF2.PdfReader(pdf_path)
            # Skip first 3 pages to avoid Table of Contents
            pdf_pages_content = []
            for i in range(3, len(reader.pages)):
                page_text = clean(reader.pages[i].extract_text() or "")
                if len(page_text) > 100:
                    pdf_pages_content.append({"title": f"Page {i+1}", "text": page_text})
            
            corpus.append({
                "source": "NIST PDF", 
                "main_topic": "Technical Specifications",
                "sub_content": pdf_pages_content
            })
            print(" - PDF data loaded.")
        except Exception as e: print(f" ! PDF Error: {e}")
    else:
        print(f" ! '{pdf_path}' not found. Skipping PDF.")

    # --- SAVE TO JSON ---
    with open('cloud_corpus.json', 'w') as f:
        json.dump(corpus, f, indent=4)
    print("\n✅ Success: 'cloud_corpus.json' created with content and sub-content.")
    return corpus

# --- 2. CHATBOT LOGIC ---
def ask_chatbot(query):
    if not os.path.exists('cloud_corpus.json'):
        return "Error: Corpus file not found."

    with open('cloud_corpus.json', 'r') as f:
        data = json.load(f)

    all_chunks = []
    source_map = []

    # Extract chunks from the JSON structure
    for item in data:
        for sub in item['sub_content']:
            # Break sub-content into smaller chunks for better matching
            sentences = sub['text'].split('. ')
            for s in sentences:
                if len(s) > 30:
                    all_chunks.append(s.strip())
                    source_map.append(item['source'])

    if not all_chunks:
        return "Knowledge base is empty."

    # Search logic
    vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
    tfidf = vectorizer.fit_transform(all_chunks + [query])
    similarity = cosine_similarity(tfidf[-1], tfidf[:-1]).flatten()
    
    if similarity.max() < 0.15:
        return "Bot: I couldn't find a specific answer. Try asking about service models or deployment."
    
    best_idx = similarity.argmax()
    return f"\n[Source: {source_map[best_idx]}]\n{all_chunks[best_idx]}."

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    # Create the JSON file first
    create_and_save_corpus()
    
    print("\n--- 🤖 Cloud Expert Chatbot ---")
    print("Type 'exit' to stop.")
    
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() == 'exit':
            break
        if not user_input:
            continue
        print(ask_chatbot(user_input))