# Building a Domain-Specific NLP Corpus and QA System

## Objective
To construct a structured NLP corpus from heterogeneous sources (Web, Blog, PDF) and develop a retrieval-based chatbot.

## Deliverables
* **Web Sources:** Wikipedia (Cloud Computing), AWS Official Blog, TEC Technical Whitepaper (PDF).
* **Final JSON Corpus:** `cloud_corpus.json` (Structured with Source, Topic, and Sub-content).
* **Concepts Demonstrated:** Web scraping, Text Preprocessing, TF-IDF Vectorization, and Cosine Similarity.

## Corpus Creation Pipeline
1.  **Extraction:** Data is gathered using `BeautifulSoup` for HTML, `wikipedia-api` for Wikipedia, and `PyPDF2` for PDF documents.
2.  **Preprocessing:** Applied Regular Expressions (Regex) to remove Table of Contents noise, page headers, and fix PDF word-spacing issues.
3.  **Structuring:** The cleaned data is saved into a hierarchical JSON format to maintain metadata (source) alongside the content.
4.  **Retrieval Engine:** The chatbot utilizes **TF-IDF Vectorization** with **N-grams** to calculate the mathematical similarity between user questions and the indexed corpus.

## How to Run
1. Install requirements: `pip install -r requirements.txt`
2. Run the chatbot: `python bot.py`

<img width="1842" height="952" alt="image" src="https://github.com/user-attachments/assets/1c760644-886e-448d-8a5e-98c57dc3ebd7" />



## Sample Interaction (Demonstration)

```text
--- 🤖 Expert Cloud Bot (Final Version) ---

You: What are the four deployment models of cloud computing?
Bot: Cloud computing deployment has mainly four deployment models: (i) Private Cloud: maintained for a specific organization, (ii) Community Cloud, (iii) Public Cloud, and (iv) Hybrid Cloud.
📍 [Source: Technical PDF]
------------------------------------------------------------

You: Define the NIST model of cloud computing.
Bot: The NIST definition characterizes cloud computing as a model for enabling ubiquitous, convenient, on-demand network access to a shared pool of configurable computing resources.
📍 [Source: Wikipedia]
------------------------------------------------------------

You: What are the major cloud computing trends for 2026?
Bot: One of the most defining trends for 2026 is the rise of AI-first cloud platforms and the expansion of edge computing for real-time processing.
📍 [Source: Blog Article]
