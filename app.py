import streamlit as st
import os
from langchain_groq import ChatGroq
from langchain_community.document_loaders import WebBaseLoader 
#embed
from langchain_ollama import OllamaEmbeddings
#chunking
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import create_retrieval_chain
from langchain_community.vectorstores import FAISS
import time

from dotenv import load_dotenv
load_dotenv()

##load groq api key
groq_api_key = os.environ.get("GROQ_API_KEY")

#state variables
if "vectorstore" not in st.session_state:
    st.session_state.embeddings=OllamaEmbeddings(model="llama2")
    st.session_state.loader=WebBaseLoader("https://docs.smith.langchain.com/")
    st.session_state.docs=st.session_state.loader.load()
    
    st.session_state.text_splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200)
    st.session_state.final_documents=st.session_state.text_splitter.split_documents(st.session_state.docs)
    st.session_state.vectorstore=FAISS.from_documents(st.session_state.final_documents,st.session_state.embeddings)
    
st.title("Chat Groq Demo")
llm=ChatGroq(model="llama-3.1-8b-instant",api_key=groq_api_key)
prompt=ChatPromptTemplate.from_messages([
    ("system", "Answer the question based on the provided context only. Please provide the most accurate response based on the question and the context."),
    ("human", "Context: {context}\n\nQuestion: {input}")
])
document_chain=create_stuff_documents_chain(llm,prompt)
retriever=st.session_state.vectorstore.as_retriever()
retrieval_chain=create_retrieval_chain(retriever,document_chain)



prompt=st.text_input("Enter your question:")

if prompt:
    start_time=time.process_time()
    response=retrieval_chain.invoke({"input":prompt})
    print(f"Time taken: {time.process_time()-start_time} seconds")
    st.write(response["answer"])
    
    with st.expander("Show Retrieval Context"):
        for i, doc in enumerate(response["context"]):
            
            st.write(doc.page_content)
            st.write("----------------------------------------------------")

    








    