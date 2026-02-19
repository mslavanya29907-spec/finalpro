A Retrieval-Augmented Generation (RAG) powered AI assistant that answers questions from multiple organizational domains such as HR, Finance, Technical, and Legal documents.

This system integrates:

     📂 Document ingestion (PDF-based)
    🧠 Semantic search using embeddings
    ⚡ FAISS vector indexing
    🚀 FastAPI backend
    🎨 Streamlit frontend
    🗄 SQLite database for chat history storage

📌 Project Overview

Organizations often have scattered documents across departments.

This project builds a Unified AI Assistant that:

    Reads documents from a docs/ folder
    Converts text into embeddings
    Stores vectors in FAISS
    Retrieves relevant context
    Generates accurate answers using an LLM
    Stores question & answer history in database

🏗 Architecture
User → Streamlit UI → FastAPI Backend → RAG Pipeline
                                      ↓
                                FAISS Vector DB
                                      ↓
                                PDF Documents
                                      ↓
                                SQLite History DB

🛠 Tech Stack

Backend
 
   FastAPI
   SQLAlchemy
   SQLite
   FAISS
   SentenceTransformers
   Groq LLM (Llama 3.3 70B)
   Frontend
   Streamlit
   Requests
   NLP / AI
   all-MiniLM-L6-v2 (Embedding Model)
   LLM via Groq API

```bash
mainproject/
│
├── docs/                         
│   ├── finance.pdf
│   ├── legal.pdf
│   ├── hr.pdf
│   └── technical.pdf
│
├── frontend/                   
│   └── app.py
│
├── models/                     
│   ├── pydantic.py              
│   └── table.py                   
│
├── services/                      
│   ├── rag.py                     
│   └── services.py            
│
├── routes/                      
│   └── routes.py
│
├── database/                      
│   ├── db.py                    
│   └── deps.py                    
│
├── main.py                        
├── database.db                    
└── README.md 
 ```          

🚀 Features

      ✅ Multi-domain document understanding
      ✅ RAG-based contextual answering
      ✅ FAISS similarity search
      ✅ LLM-powered response generation
      ✅ Persistent chat history
      ✅ REST API endpoints
      ✅ Streamlit chat interface
      ✅ Error handling & debugging

📥 Installation

1️⃣ Clone the repository
git clone https://github.com/your-username/multi-domain-rag.git
cd multi-domain-rag

2️⃣ Install dependencies
pip install -r requirements.txt


Or manually:

pip install fastapi uvicorn streamlit sqlalchemy faiss-cpu sentence-transformers groq pypdf requests

3️⃣ Set Environment Variable (Recommended)

Instead of hardcoding API key:

set GROQ_API_KEY=your_api_key_here   # Windows
export GROQ_API_KEY=your_api_key_here  # Mac/Linux

▶️ Run the Application
Start Backend
uvicorn main:app --reload


Backend runs at:

http://127.0.0.1:8000

Start Frontend
streamlit run app.py


Frontend runs at:

http://localhost:8501

🔌 API Endpoints
1️⃣ Ask Question

POST /ask

{
  "question": "What is the HR leave policy?"
}


Response:

{
  "answer": "Employees are entitled to 20 paid leaves per year."
}

2️⃣ Get History

GET /history

Response:

[
  {
    "id": 1,
    "question": "What is HR leave policy?",
    "answer": "Employees are entitled to 20 paid leaves per year."
  }
]

🧠 How RAG Works in This Project

         Load PDFs from docs/
         Extract text using pypdf
         Split into chunks
         Convert chunks to embeddings
         Store embeddings in FAISS

On query:

     Embed user question
     Perform similarity search
     Retrieve top relevant chunks
     Pass context to LLM
     Generate answer


Save Q&A in SQLite database

🎯 Example Use Cases

    HR Policy Assistant
    Financial Regulation Query Bot
    Technical Documentation Support
    Legal Policy Lookup
    Internal Knowledge Base Chatbot

🔒 Security Notes

    API keys should not be hardcoded
    Use environment variables
    Consider authentication for production

🚀 Future Enhancements

        User authentication
        Role-based access
        FAISS persistence
        Pagination for history
        Deployment on cloud (AWS / Azure / Render)
        Docker containerization
        Multi-user chat sessions

📜 License

This project is for educational and internship purposes.