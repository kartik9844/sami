import os
import shutil
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_text_splitters import RecursiveCharacterTextSplitter

import prompts

class RAGPipeline:
    def __init__(self):
        # Load API key from .env
        load_dotenv()
        
        # Initialise HuggingFaceEmbeddings (all-MiniLM-L6-v2)
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        
        self.persist_directory = "./chroma_db"
        
        # Initialise ChromaDB (persistent local DB)
        self.vectorstore = Chroma(
            embedding_function=self.embeddings,
            persist_directory=self.persist_directory
        )
        
        # Initialise Gemini model
        self.llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")

    def load_profile(self, text, source_name):
        # Clear DB before insert
        if hasattr(self, 'vectorstore') and self.vectorstore is not None:
            try:
                # Delete the collection to clear out previous data cleanly
                self.vectorstore.delete_collection()
            except Exception:
                pass
            # Release the handle
            self.vectorstore = None
            
        if os.path.exists(self.persist_directory):
            try:
                shutil.rmtree(self.persist_directory)
            except Exception as e:
                print(f"Directory clear warning (safe to ignore if collection deleted): {e}")
                
        # Re-initialize ChromaDB after clearing directory
        self.vectorstore = Chroma(
            embedding_function=self.embeddings,
            persist_directory=self.persist_directory
        )
        
        # Split text
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )
        
        chunks = text_splitter.split_text(text)
        metadatas = [{"source": source_name} for _ in chunks]
        
        # Store embeddings
        if chunks:
            self.vectorstore.add_texts(texts=chunks, metadatas=metadatas)
            
        return len(chunks)

    def retrieve_context(self, query, k=4):
        # Retrieve top k chunks
        docs = self.vectorstore.similarity_search(query, k=k)
        
        # Return combined text
        return "\n\n".join([doc.page_content for doc in docs])

    def generate_content(self, video_idea, platform):
        # Fetch context
        context = self.retrieve_context(video_idea)
        
        # Apply prompt
        if platform == "youtube_titles":
            prompt = prompts.youtube_titles_template.format(context=context, video_idea=video_idea)
        elif platform == "youtube_description":
            prompt = prompts.youtube_description_template.format(context=context, video_idea=video_idea)
        elif platform == "instagram":
            prompt = prompts.instagram_caption_template.format(context=context, video_idea=video_idea)
        elif platform == "facebook":
            prompt = prompts.facebook_caption_template.format(context=context, video_idea=video_idea)
        else:
            raise ValueError(f"Unknown platform: {platform}")
            
        # Call Gemini
        response = self.llm.invoke(prompt)
        
        # Return output
        return response.content

    def generate_all_content(self, video_idea):
        return {
            "youtube_titles": self.generate_content(video_idea, "youtube_titles"),
            "youtube_description": self.generate_content(video_idea, "youtube_description"),
            "instagram": self.generate_content(video_idea, "instagram"),
            "facebook": self.generate_content(video_idea, "facebook")
        }
