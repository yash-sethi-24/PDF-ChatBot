import streamlit as st
from PyPDF2 import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
import os


from dotenv import load_dotenv
load_dotenv()

from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory

def get_text(pdf_docs):
  
    text = ""
    for pdf in pdf_docs:
        try:
            pdf_reader = PdfReader(pdf)
            for page in pdf_reader.pages:
                text += page.extract_text() or ""
        except Exception as e:
            st.error(f"Error reading PDF {pdf.name}: {e}")
    return text

def get_chunks(text, chunk_size=1000, chunk_overlap=20):
   
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, 
        chunk_overlap=chunk_overlap
    )
    chunks = text_splitter.split_text(text)
    return chunks

def get_vector_store(text_chunks):
  
    try:
        # Use OpenAI embeddings 
        embeddings = OpenAIEmbeddings(openai_api_key=os.getenv("OPENAI_API_KEY"))
        vector_store = FAISS.from_texts(text_chunks, embedding=embeddings)
        return vector_store
    except Exception as e:
        st.error(f"Error creating vector store: {e}")
        return None

def get_conversational_chain(vector_store):
   
    try:
        # Use OpenAI Chat model
        llm = ChatOpenAI(
            temperature=0.3, 
            model="gpt-3.5-turbo",
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )
        memory = ConversationBufferMemory(
            memory_key="chat_history", 
            return_messages=True
        )
        conversation_chain = ConversationalRetrievalChain.from_llm(
            llm=llm,
            retriever=vector_store.as_retriever(),
            memory=memory
        )
        return conversation_chain
    except Exception as e:
        st.error(f"Error creating conversation chain: {e}")
        return None

def user_input(user_question):
  
    if st.session_state.conversation is None:
        st.warning("Please upload and process PDFs first.")
        return

    try:
        response = st.session_state.conversation({'question': user_question})
        st.session_state.chatHistory = response['chat_history']
        
        # Clear previous messages
        st.empty()
        
        # Display conversation history
        for i, message in enumerate(st.session_state.chatHistory):
            if i % 2 == 0:
                st.markdown(f"**HUMAN:** {message.content}")
            else:
                st.markdown(f"**BOT:** {message.content}")
    except Exception as e:
        st.error(f"Error processing question: {e}")

def main():
  
    st.set_page_config(page_title="PDF Chat Assistant", page_icon="📄")
    st.header("PDF Chat: Ask Anything About Your Documents 💬")

    # Initialize session state
    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    
    if "chatHistory" not in st.session_state:
        st.session_state.chatHistory = None

    # User question input
    user_ques = st.text_input("Ask a question about your PDF")
    if user_ques:
        user_input(user_ques)

    # Sidebar for PDF upload
    with st.sidebar:
        st.title("PDF Processing")
        st.subheader("Upload Documents")
        pdf_docs = st.file_uploader(
            "Upload PDF files", 
            type=['pdf'], 
            accept_multiple_files=True
        )
        
        if st.button("Process PDFs"):
            if pdf_docs:
                with st.spinner("Processing PDFs..."):
                    # Extract text from PDFs
                    raw_text = get_text(pdf_docs)
                    
                    if raw_text:
                        # Create text chunks
                        text_chunks = get_chunks(raw_text)
                        
                        # Create vector store
                        vector_store = get_vector_store(text_chunks)
                        
                        if vector_store:
                            # Create conversation chain
                            st.session_state.conversation = get_conversational_chain(vector_store)
                            st.success("PDFs processed successfully!")
            else:
                st.warning("Please upload PDF files first.")

if __name__ == "__main__":
    main()