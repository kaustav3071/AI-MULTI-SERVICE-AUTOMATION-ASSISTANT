import os
import re
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()
PERSIST_DIRECTORY = os.path.join(os.path.dirname(__file__), '..', 'db', 'kaustav_chroma_db')
embeddings_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
db = Chroma(
    persist_directory=PERSIST_DIRECTORY,
    embedding_function=embeddings_model,
    collection_name="kaustav_profile",
    collection_metadata={"hnsw:space": "cosine"}
)
model = ChatOpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    model="mistralai/mistral-7b-instruct",
    temperature=0.3
)

class KaustavAI:
    """
    Kaustav AI Agent - A specialized RAG-based assistant that answers questions about Kaustav Das.
    It uses a vector database to retrieve relevant information and denies questions from other domains.
    """
    
    def __init__(self):
        self.conversation_history = []
        self.retriever = db.as_retriever(search_kwargs={"k": 3})
    
    def is_kaustav_related(self, question: str) -> bool:
        """
        Determine if the question is related to Kaustav.
        Uses keyword matching and AI-based classification.
        """
        question_lower = question.lower()
        
        kaustav_keywords = [
            'kaustav', 'you', 'your', 'yourself',
            'education', 'skills', 'projects', 'experience',
            'internship', 'qualification', 'contact',
            'portfolio', 'github', 'linkedin',
            'cgpa', 'grade', 'university', 'charusat'
        ]
        
        non_kaustav_keywords = [
            'train', 'ticket', 'route', 'schedule',
            'calculate', 'sum', 'multiply', 'divide',
            'weather', 'news', 'stock', 'price',
            'capital', 'country', 'president', 'history'
        ]
        
        for keyword in non_kaustav_keywords:
            if keyword in question_lower:
                return False
        
        for keyword in kaustav_keywords:
            if keyword in question_lower:
                return True
        
        generic_patterns = [
            r'\b(what|who) is (the|a)\b',
            r'\bcalculate\b',
            r'\bfind (trains|flights|hotels)\b',
            r'\b(capital|president|population) of\b'
        ]
        
        for pattern in generic_patterns:
            if re.search(pattern, question_lower):
                return False
        
        return True
    
    def reformulate_question(self, user_question: str) -> str:
        """
        Reformulate follow-up questions using conversation history to make them standalone.
        """
        if not self.conversation_history:
            return user_question
        
        history_text = "\n".join([
            f"Q: {item['question']}\nA: {item['answer']}"
            for item in self.conversation_history[-3:]  # Last 3 exchanges
        ])
        
        messages = [
            SystemMessage(content=f"""You are a question reformulation assistant. Rewrite the follow-up question to be standalone and clear.

Conversation History:
{history_text}

Instructions:
- Rewrite the question to include relevant context from history
- Make it a complete, standalone question
- Output ONLY the reformulated question, nothing else
- Do not add explanations or prefixes"""),
            HumanMessage(content=user_question)
        ]
        
        try:
            result = model.invoke(messages)
            reformulated = result.content.strip()
            
            reformulated = re.sub(r'<s>|</s>|\[/?OUT\]|\[/?INST\]', '', reformulated).strip()
            reformulated = re.sub(r'^[-\s]+|[-\s]+$', '', reformulated).strip()
            
            if reformulated:
                return reformulated
        except Exception as e:
            print(f"Warning: Question reformulation failed: {e}")
        
        return user_question
    
    def ask(self, user_question: str) -> str:
        """
        Main method to ask a question to Kaustav AI.
        Returns an answer based on the knowledge base or denies non-Kaustav questions.
        """
        print(f"\n[Kaustav AI] User Question: {user_question}")
        
        if not self.is_kaustav_related(user_question):
            return ("I'm Kaustav AI, a specialized assistant that only answers questions about Kaustav Das. "
                   "Your question seems to be about a different topic. "
                   "Please use the main chat at /chat for general questions, train searches, calculations, and other topics.")
        
        search_question = self.reformulate_question(user_question)
        if search_question != user_question:
            print(f"[Kaustav AI] Reformulated: {search_question}")
        
        try:
            docs = self.retriever.invoke(search_question)
            print(f"[Kaustav AI] Retrieved {len(docs)} relevant chunks")
        except Exception as e:
            print(f"[Kaustav AI] Retrieval error: {e}")
            return "I apologize, but I encountered an error retrieving information. Please try again."
        
        context_text = "\n\n".join(doc.page_content for doc in docs)
        
        combined_input = f"""You are Kaustav AI, a knowledgeable assistant about Kaustav Das. Answer the following question using ONLY the information from the provided context.

Context about Kaustav Das:
{context_text}

Question: {user_question}

Instructions:
- Provide a clear, friendly, and informative answer
- Use only information from the context above
- Do not add external knowledge or make assumptions
- If the context doesn't contain enough information, say "I don't have that specific information in my knowledge base about Kaustav."
- Be conversational and helpful
- Use first person when appropriate (e.g., "My education...", "I have experience in...")

Answer:"""
        
        messages = [
            SystemMessage(content="You are Kaustav AI, answering questions about Kaustav Das."),
            HumanMessage(content=combined_input)
        ]
        
        try:
            result = model.invoke(messages)
            answer = result.content.strip()
            
            if not answer:
                answer = "I apologize, but I couldn't generate a proper response. Please rephrase your question."
            
            self.conversation_history.append({
                "question": user_question,
                "answer": answer
            })
            
            print(f"[Kaustav AI] Generated response ({len(answer)} chars)")
            return answer
            
        except Exception as e:
            print(f"[Kaustav AI] Generation error: {e}")
            return "I apologize, but I encountered an error generating a response. Please try again."
    
    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history = []
        print("[Kaustav AI] Conversation history cleared")

kaustav_ai = KaustavAI()

def get_kaustav_ai() -> KaustavAI:
    """Get the global Kaustav AI instance."""
    return kaustav_ai
