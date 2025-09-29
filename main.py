import os
import chromadb
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
import streamlit as st

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="PC Builder Chatbot",
    layout="wide",
)

def setup_chromadb():
    """Initialize ChromaDB with default embedding function."""
    persistent_path = os.path.join(os.getcwd(), "chroma_db")
    os.makedirs(persistent_path, exist_ok=True)
    chroma_client = chromadb.PersistentClient(path=persistent_path)
    collection = chroma_client.get_or_create_collection(
        name="pc_parts"
    )
    return collection

def setup_llm():
    """Initialize the LLM."""
    llm = init_chat_model(
        model="gemini-2.5-flash-lite", 
        temperature=0, 
        api_key=os.getenv("GEMINI_API_KEY"), 
        model_provider="google_genai"
    )
    return llm

def query_embeddings(collection, query):
    
    results = collection.query(
        query_texts=[query],
        n_results=7,
        include=["documents", "metadatas"],
    )
    return results



def retrieve_context(collection, query,  llm, chat_history=None):
    """Retrieve the context from the ChromaDB collection."""

    if not chat_history:
        results = query_embeddings(collection, query)
        return results

    rewrite_prompt = f"""You are a query rewriter for a PC parts database. Rewrite the user's current question to be more specific and searchable by incorporating relevant context from the conversation history.

Conversation History:
{chat_history}

Current Question: {query}

Rewrite the question to be more specific and searchable for PC parts. If the current question references something from the conversation (like "that CPU", "this motherboard", "it", etc.), replace those references with the actual component names mentioned earlier. Keep the rewritten query focused on PC parts and components.

Rewrite the question:
"""

    rewrite_response = llm.invoke(rewrite_prompt)
    rewritten_query = rewrite_response.content if hasattr(rewrite_response, 'content') else str(rewrite_response)
    results = query_embeddings(collection, rewritten_query)
    return results


def generate_response(llm, query, results, chat_history=None):
    """Generate a response using the LLM with the prompt template."""
    
    # Extract documents from results
    documents = results.get('documents', [[]])[0]  # Get first query's documents
    context = "\n".join(documents) if documents else "No relevant context found."
    
    # Create the prompt template
    prompt_template = f"""You are a helpful PC building assistant. Use the following pieces of retrieved context to answer the question. If you don't know the answer, just say that you don't know. Keep your answer concise and helpful.

    {f"Previous conversation context: {chat_history}" if chat_history else ""}

    Current Question: {query}

    Relevant PC Parts Context: {context}

    Answer:"""
    
    # Generate response using the LLM
    response = llm.invoke(prompt_template)
    return response.content if hasattr(response, 'content') else str(response)

def _escape_streamlit_markdown(text: str) -> str:
    """Escape characters that Streamlit Markdown treats specially.

    Currently we only escape dollar signs to prevent unintended LaTeX rendering,
    which can change fonts and strip spaces (e.g., "$500" -> math mode).
    """
    if not isinstance(text, str):
        return text
    return text.replace("$", r"\$")

def initialize_session_state():
    """Initialize session state variables."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "collection" not in st.session_state:
        st.session_state.collection = None
    if "llm" not in st.session_state:
        st.session_state.llm = None

def main():
    initialize_session_state()
    
    # Initialize ChromaDB and LLM
    if st.session_state.collection is None:
        with st.spinner("Initializing ChromaDB..."):
            st.session_state.collection = setup_chromadb()
    
    if st.session_state.llm is None:
        with st.spinner("Initializing LLM..."):
            st.session_state.llm = setup_llm()
    
    # Sidebar
    with st.sidebar:
        st.title("PC Builder Chatbot")
        st.markdown("Ask me anything about PC parts and building!")
        
        # Clear chat history button
        if st.button("Clear Chat History", type="secondary"):
            st.session_state.messages = []
            st.rerun()
        
    
    # Main chat interface
    st.title("PC Builder Assistant")
    st.markdown("Welcome! I can help you with PC building questions, part recommendations, and compatibility checks.")
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(_escape_streamlit_markdown(message["content"]))
    
    # Chat input
    if prompt := st.chat_input("Ask me about PC parts or building..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(_escape_streamlit_markdown(prompt))
        
        # Generate and display assistant response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                # Retrieve context from ChromaDB
                results = retrieve_context(st.session_state.collection, prompt, st.session_state.llm, st.session_state.messages[:-1])
                
                # Generate response
                response = generate_response(
                    st.session_state.llm, 
                    prompt, 
                    results, 
                    chat_history=st.session_state.messages[:-1]  # Exclude current message
                )
                
                st.markdown(_escape_streamlit_markdown(response))
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})

if __name__ == "__main__":
    main()
    

