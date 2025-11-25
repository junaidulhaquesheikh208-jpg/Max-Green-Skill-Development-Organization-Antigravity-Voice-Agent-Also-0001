import os
import pandas as pd
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.text_splitter import CharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain.docstore.document import Document

# Load environment variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

class SchoolChatbot:
    def __init__(self):
        self.vectorstore = None
        self.llm = None
        self.qa_chain = None
        self.initialize_system()

    def initialize_system(self):
        print("Initializing School Chatbot System...")
        # 1. Load Data
        try:
            if not os.path.exists("school_faq.csv"):
                print("Error: school_faq.csv not found.")
                return

            df = pd.read_csv("school_faq.csv")
            documents = []
            for _, row in df.iterrows():
                # Combine question and answer for context
                content = f"Question: {row['question']}\nAnswer: {row['answer']}"
                documents.append(Document(page_content=content))
            
            # 2. Split Text (Optional for short FAQs but good practice)
            text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
            texts = text_splitter.split_documents(documents)

            # 3. Embeddings
            # Using a lightweight model suitable for CPU/Free tier
            embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

            # 4. Vector Store
            # Persist directory not set, so it's in-memory (rebuilds on restart) - good for small data
            self.vectorstore = Chroma.from_documents(texts, embeddings)

            # 5. LLM (Groq)
            if not GROQ_API_KEY:
                print("Warning: GROQ_API_KEY not found in environment variables.")
            
            self.llm = ChatGroq(
                temperature=0, 
                groq_api_key=GROQ_API_KEY, 
                model_name="llama-3.3-70b-versatile" 
            )

            # 6. QA Chain
            self.qa_chain = RetrievalQA.from_chain_type(
                llm=self.llm,
                chain_type="stuff",
                retriever=self.vectorstore.as_retriever()
            )
            print("System Initialized Successfully")
        except Exception as e:
            print(f"Error initializing system: {e}")

    def get_answer(self, query):
        if not self.qa_chain:
            return "System not initialized. Please check API keys and data file."
        try:
            # Run the chain
            response = self.qa_chain.run(query)
            return response
        except Exception as e:
            return f"Error generating answer: {e}"

# Singleton instance for easy import
chatbot = SchoolChatbot()

def ask_bot(query):
    return chatbot.get_answer(query)
