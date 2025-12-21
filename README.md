# 🤖 AI Assistant Hub

A comprehensive AI-powered multi-service automation platform that combines intelligent chat assistance, document processing, and specialized knowledge retrieval into a single, seamless application.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)
![React](https://img.shields.io/badge/React-19.2-blue.svg)
![TypeScript](https://img.shields.io/badge/TypeScript-5.9-blue.svg)
![LangChain](https://img.shields.io/badge/LangChain-Latest-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

### 🧠 AI Chat Assistant
- **Multi-Agent Intelligence**: Powered by LangGraph and LangChain ReAct agents
- **Persistent Memory**: Conversation history with context-aware responses
- **Tool Integration**: Seamlessly executes specialized tools based on user queries

### 🚂 Train Search System
- Search trains between cities with comprehensive details
- Real-time pricing, schedules, and duration information
- Smart filtering for cheapest/fastest routes

### 🧮 Smart Calculator
- Natural language math processing
- Automatic expression extraction and evaluation
- Supports complex mathematical operations

### 📄 PDF Document Processing
- Upload and analyze PDF documents
- AI-powered summarization
- Text extraction with intelligent parsing
- Conversation-integrated document insights

### 👤 Kaustav AI - RAG-Powered Personal Assistant
- Specialized knowledge base about Kaustav Das
- Vector database retrieval with ChromaDB
- Context-aware question reformulation
- Domain-specific filtering to ensure relevant responses

### 🔐 User Authentication
- Secure JWT-based authentication
- User registration and login
- Protected API routes

### 📧 Contact System
- Email integration with Flask-Mail
- Contact form submission
- Automated email notifications

## 🛠️ Tech Stack

### Backend
- **Framework**: Flask (Python)
- **AI/ML**: 
  - LangChain & LangGraph for agent orchestration
  - LangChain-Groq (Llama 3.1)
  - OpenRouter API (Mistral 7B)
  - HuggingFace Embeddings (all-MiniLM-L6-v2)
- **Vector Database**: ChromaDB for RAG implementation
- **Authentication**: JWT (PyJWT)
- **Email**: Flask-Mail
- **Database**: SQLite with custom chat memory
- **PDF Processing**: PyMuPDF

### Frontend
- **Framework**: React 19.2 with TypeScript
- **Build Tool**: Vite
- **Styling**: TailwindCSS
- **Routing**: React Router DOM v7
- **HTTP Client**: Axios
- **Animations**: Framer Motion
- **Icons**: Lucide React
- **State Management**: React Context API

## 📁 Project Structure

```
AI-ASSISTANT-HUB/
├── backend/
│   ├── agents/
│   │   ├── agent.py              # Main LangGraph agent
│   │   └── kaustav_agent.py      # Specialized RAG agent
│   ├── databases/
│   │   └── database.py           # Database initialization
│   ├── db/
│   │   └── kaustav_chroma_db/    # Vector database storage
│   ├── knowledge/                # Knowledge base documents
│   ├── memory/
│   │   └── chat_memory.py        # Conversation persistence
│   ├── routes/
│   │   ├── auth_routes.py        # Authentication endpoints
│   │   ├── chat_routes.py        # Chat & PDF endpoints
│   │   ├── contact_routes.py     # Contact form endpoints
│   │   └── kaustav_routes.py     # Kaustav AI endpoints
│   ├── tools/
│   │   ├── calculator_tool.py    # Math calculator
│   │   ├── train_search.py       # Train search logic
│   │   ├── train_data.py         # Train database
│   │   ├── pdf_summarizer.py     # PDF processing
│   │   └── setup_kaustav_db.py   # Vector DB setup
│   ├── utils/
│   │   └── pdf_utils.py          # PDF utilities
│   ├── uploads/                  # Uploaded files storage
│   ├── app.py                    # Flask application entry
│   ├── requirements.txt          # Python dependencies
│   └── .env.example              # Environment template
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.tsx        # Navigation component
│   │   │   └── Footer.tsx        # Footer component
│   │   ├── context/
│   │   │   └── AuthContext.tsx   # Authentication context
│   │   ├── pages/
│   │   │   ├── Welcome.tsx       # Landing page
│   │   │   ├── Login.tsx         # Login page
│   │   │   ├── Register.tsx      # Registration page
│   │   │   ├── Chat.tsx          # Main chat interface
│   │   │   └── KaustavChat.tsx   # Kaustav AI interface
│   │   ├── services/
│   │   │   └── api.ts            # API service layer
│   │   ├── App.tsx               # Main app component
│   │   └── main.tsx              # App entry point
│   ├── package.json              # Node dependencies
│   ├── tailwind.config.js        # Tailwind configuration
│   ├── vite.config.ts            # Vite configuration
│   └── .env                      # Frontend environment
│
└── README.md                     # This file
```

## 🚀 Getting Started

### Prerequisites

- **Python**: 3.8 or higher
- **Node.js**: 16.x or higher
- **npm**: 8.x or higher

### Environment Variables

#### Backend (.env)
Create a `.env` file in the `backend/` directory:

```env
SECRET_KEY=your-secret-key-here
GROQ_API_KEY=your-groq-api-key
OPENROUTER_API_KEY=your-openrouter-api-key

# Email Configuration (Optional)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

#### Frontend (.env)
Create a `.env` file in the `frontend/` directory:

```env
VITE_API_URL=http://localhost:5000
```

### Installation

#### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/AI-Assistant-Hub.git
cd AI-Assistant-Hub
```

#### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up Kaustav AI vector database (optional)
python tools/setup_kaustav_db.py

# Run the Flask server
python app.py
```

The backend server will start on `http://localhost:5000`

#### 3. Frontend Setup

```bash
# Open new terminal and navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will start on `http://localhost:5173`

## 📖 Usage

### 1. Register & Login
- Navigate to the welcome page
- Click "Get Started" to register a new account
- Login with your credentials

### 2. Main Chat Interface
Access various AI-powered features:

**Train Search:**
```
"Show me trains from Ahmedabad to Surat"
"What's the cheapest train from Mumbai to Delhi?"
```

**Calculator:**
```
"Calculate 125 * 45"
"What is the sum of 100 + 250 + 75?"
```

**PDF Upload:**
- Click the upload button
- Select a PDF file (max 10MB)
- Receive an AI-generated summary
- Ask follow-up questions about the document

### 3. Kaustav AI
- Click "Kaustav AI" in the navigation
- Ask questions about Kaustav's education, projects, skills, or experience
- Benefits from specialized RAG retrieval for accurate responses

### 4. Contact
- Fill out the contact form
- Messages are sent to the configured email

## 🏗️ Architecture

### Agent Workflow
```mermaid
graph TD
    A[User Query] --> B{Agent Router}
    B -->|Train Query| C[Train Search Tool]
    B -->|Math Query| D[Calculator Tool]
    B -->|PDF Query| E[PDF Summarizer]
    B -->|General Query| F[LLM Response]
    C --> G[Formatted Response]
    D --> G
    E --> G
    F --> G
    G --> H[Save to Memory]
    H --> I[Return to User]
```

### Kaustav AI RAG Pipeline
```mermaid
graph LR
    A[User Question] --> B[Domain Filter]
    B -->|Kaustav-related| C[Question Reformulation]
    B -->|Other topics| D[Polite Rejection]
    C --> E[Vector Search]
    E --> F[Retrieve Top 3 Chunks]
    F --> G[Generate Response]
    G --> H[Return Answer]
```

## 🎯 Key Highlights

### Intelligent Tool Selection
The agent automatically selects the appropriate tool based on the user's input using LangGraph's ReAct framework:
- **Natural Language Understanding**: Parses user intent
- **Dynamic Tool Invocation**: Calls the right tool at the right time
- **Response Synthesis**: Combines tool outputs with natural language

### RAG-Based Knowledge Retrieval
Kaustav AI uses advanced retrieval-augmented generation:
- **Vector Embeddings**: Semantic search with HuggingFace models
- **ChromaDB**: Efficient similarity search
- **Context-Aware**: Reformulates follow-up questions for better retrieval
- **Domain Filtering**: Ensures responses stay on-topic

### Conversation Memory
- **User-Specific**: Each user has isolated chat history
- **Context Window**: Maintains last 5 exchanges for context
- **Persistent Storage**: SQLite database for reliability
- **PDF Integration**: Stores document content with conversations

## 🔧 API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - User login

### Chat
- `POST /chat` - Send message to AI agent (requires auth)
- `POST /upload-pdf` - Upload and summarize PDF (requires auth)
- `POST /clear-history` - Clear chat history (requires auth)

### Kaustav AI
- `POST /kaustav/chat` - Chat with Kaustav AI (requires auth)
- `POST /kaustav/clear-history` - Clear Kaustav chat history (requires auth)

### Contact
- `POST /contact` - Submit contact form

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [LangChain](https://langchain.com/) - Framework for LLM applications
- [LangGraph](https://langchain-ai.github.io/langgraph/) - Agent orchestration
- [ChromaDB](https://www.trychroma.com/) - Vector database
- [Groq](https://groq.com/) - Fast LLM inference
- [OpenRouter](https://openrouter.ai/) - LLM API gateway
- [HuggingFace](https://huggingface.co/) - Embedding models

## 📧 Contact

**Kaustav Das**
- GitHub: [@kaustav3071](https://github.com/kaustav3071)
- Email: kaustavdas2027@gmail.com

---

<p align="center">Made with ❤️ by Kaustav Das</p>
<p align="center">⭐ Star this repo if you find it useful!</p>
