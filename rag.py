import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from utils.pdf_loader import load_pdf
from utils.splitter import split_documents
from utils.vector_store import create_vector_store

# Load environment variables
load_dotenv()

# Get Gemini API Key
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

# Load PDF
documents = load_pdf("internship_guide.pdf")

# Split into chunks
chunks = split_documents(documents)

# Create FAISS Vector Store
vector_store = create_vector_store(chunks, api_key)

# Create Retriever
retriever = vector_store.as_retriever(
    search_kwargs={"k": 10}
)

# Initialize Gemini Model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=api_key,
    temperature=0
)


def ask_question(question):

    # Retrieve relevant chunks
    docs = retriever.invoke(question)

    # Combine retrieved chunks
    context = "\n\n".join([doc.page_content for doc in docs])

    # Prompt
    prompt = f"""
You are a DStarix Internship Guide Assistant.

Read the complete context carefully before answering.

Instructions:
- Answer ONLY using the provided context.
- Do NOT use outside knowledge.
- If information is spread across multiple chunks, combine it into one complete answer.
- If the context contains bullet points, include ALL relevant bullet points.
- Do NOT skip important information.
- If the answer is not available in the context, reply exactly:
"The information is not available in the internship guide."

Context:
{context}

Question:
{question}

Answer:
"""

    # Generate response
    response = llm.invoke(prompt)

    return response.content