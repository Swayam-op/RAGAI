# query.py

import sys
import os
import google.generativeai as genai
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from config import CHROMA_PATH

SIMILARITY_THRESHOLD = 0.5  # Minimum similarity required


def ask_question(query: str):
    """
    Custom retrieval with similarity threshold check.
    If similarity is below threshold → return 'Answer not found'.
    """

# ✅ Load Google Generative AI embeddings
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001"
    )

    # ✅ Load existing vector DB
    db = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings
    )

    results = db.similarity_search_with_score(query, k=3)

    if not results:
       print("Answer not found")
       return

    top_doc, top_distance = results[0]

    print(f"\n🔍 Top Distance Score: {top_distance:.2f}")
   
    # Convert distance → similarity
    top_similarity = top_distance

    print(f"\n🔍 Top Similarity Score: {top_similarity:.2f}")

    # ✅ Threshold check
    if top_similarity < SIMILARITY_THRESHOLD:
        print("\nAnswer not found")
        return

    # ✅ Build context from top results
    context = "\n\n".join([doc.page_content for doc, _ in results])

    # ✅ Configure Gemini API
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY environment variable not set.")
        return
    
    genai.configure(api_key=api_key)

    prompt = f"""
You are a helpful assistant.

Answer the question using ONLY the context below.
If the answer is not found in the context, respond exactly with:
"Answer not found"

Context:
{context}

Question:
{query}

Answer:
"""
    
    try:
         # ✅ Create Gemini model and generate response
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(prompt)

        print("\n🧠 Answer:\n")
        print(response.text)
    except Exception as e:
        print(f"Error generating response: {e}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Please provide a question.")
        sys.exit(1)

    question = sys.argv[1]
    ask_question(question)