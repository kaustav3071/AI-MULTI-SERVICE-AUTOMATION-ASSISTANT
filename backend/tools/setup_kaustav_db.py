import os
import sys
from pathlib import Path

# Add parent directory to path to import modules
sys.path.append(str(Path(__file__).parent.parent))

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv

load_dotenv()

def setup_kaustav_vector_db():
    """
    One-time setup script to ingest kaustav_profile.txt into a dedicated ChromaDB vector database.
    """
    print("="*60)
    print("Setting up Kaustav AI Vector Database")
    print("="*60)
    
    # Define paths
    knowledge_path = os.path.join(os.path.dirname(__file__), '..', 'knowledge', 'kaustav_profile.txt')
    persist_directory = os.path.join(os.path.dirname(__file__), '..', 'db', 'kaustav_chroma_db')
    
    # Check if knowledge file exists
    if not os.path.exists(knowledge_path):
        raise FileNotFoundError(f"Knowledge file not found: {knowledge_path}")
    
    print(f"\n✓ Found knowledge file: {knowledge_path}")
    
    # Step 1: Load document
    print("\n[1/4] Loading document...")
    loader = TextLoader(knowledge_path, encoding='utf-8')
    documents = loader.load()
    
    print(f"  → Loaded {len(documents)} document(s)")
    print(f"  → Total characters: {len(documents[0].page_content)}")
    print(f"  → Preview: {documents[0].page_content[:100]}...")
    
    # Step 2: Split into chunks
    print("\n[2/4] Splitting into chunks...")
    text_splitter = CharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100,
        separator="\n"
    )
    chunks = text_splitter.split_documents(documents)
    
    print(f"  → Created {len(chunks)} chunks")
    for i, chunk in enumerate(chunks[:3]):
        print(f"  → Chunk {i+1} preview: {chunk.page_content[:80]}...")
    if len(chunks) > 3:
        print(f"  → ... and {len(chunks)-3} more chunks")
    
    # Step 3: Create embeddings
    print("\n[3/4] Creating embeddings...")
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    print("  → Using model: sentence-transformers/all-MiniLM-L6-v2")
    
    # Step 4: Store in ChromaDB
    print("\n[4/4] Storing in ChromaDB...")
    
    # Remove existing database if it exists
    if os.path.exists(persist_directory):
        import shutil
        print(f"  → Removing existing database at {persist_directory}")
        shutil.rmtree(persist_directory)
    
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=persist_directory,
        collection_name="kaustav_profile",
        collection_metadata={"hnsw:space": "cosine"}
    )
    
    print(f"  → Vector database created at: {persist_directory}")
    print(f"  → Collection: kaustav_profile")
    
    # Test retrieval
    print("\n[TEST] Testing retrieval...")
    test_query = "Who is Kaustav?"
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    results = retriever.invoke(test_query)
    
    print(f"  → Query: {test_query}")
    print(f"  → Retrieved {len(results)} relevant chunks:")
    for i, doc in enumerate(results, 1):
        preview = doc.page_content[:100].replace('\n', ' ')
        print(f"     {i}. {preview}...")
    
    print("\n" + "="*60)
    print("✓ Setup complete! Kaustav AI vector database is ready.")
    print("="*60)

if __name__ == "__main__":
    setup_kaustav_vector_db()
