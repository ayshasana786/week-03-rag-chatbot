# DStarix Internship Guide Chatbot (RAG)

## Project Description

This project is a Retrieval-Augmented Generation (RAG) chatbot developed as part of the DStarix Generative AI Internship - Week 3 assignment.

The chatbot answers user questions based on the provided Internship Guide PDF using LangChain, Google Gemini, and FAISS.

---

## Features

- Load PDF documents
- Split text into chunks
- Generate embeddings using Gemini
- Store embeddings in FAISS
- Retrieve relevant information
- Answer questions using Gemini
- Reject questions not found in the document

---

## Technologies Used

- Python
- LangChain
- Google Gemini API
- FAISS
- PyPDF
- python-dotenv

---

## Project Structure

```
Week-03-RAG-Chatbot/
│
├── app.py
├── rag.py
├── internship_guide.pdf
├── README.md
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
│
└── utils/
    ├── pdf_loader.py
    ├── splitter.py
    └── vector_store.py
```

---

## Installation

Clone the repository:

```bash
git clone <repository_url>
```

Move into the project folder:

```bash
cd Week-03-RAG-Chatbot
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file and add your Gemini API key.

```
GOOGLE_API_KEY=your_api_key_here
```

---

## Run the Project

```bash
python app.py
```

---

## Example Questions

- What is the weekly task?
- What are the learning topics?
- What are the expected deliverables?

---

## Author

Aysha Sana

DStarix Generative AI Internship - Week 3