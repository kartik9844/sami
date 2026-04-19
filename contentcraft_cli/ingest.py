import os
import glob
from rag_pipeline import RAGPipeline

def main():
    print("Initialize RAG Pipeline...")
    pipeline = RAGPipeline()
    
    profiles_dir = "profiles"
    if not os.path.exists(profiles_dir):
        print(f"Directory '{profiles_dir}' not found.")
        return
        
    txt_files = glob.glob(os.path.join(profiles_dir, "*.txt"))
    if not txt_files:
        print(f"No .txt files found in {profiles_dir}/")
        return
        
    combined_text = ""
    for file_path in txt_files:
        with open(file_path, 'r', encoding='utf-8') as f:
            combined_text += f.read() + "\n\n"
            
    chunks_stored = pipeline.load_profile(combined_text, source_name="profiles")
    
    print("Profile loaded successfully")
    print(f"Chunks stored: {chunks_stored}")

if __name__ == "__main__":
    main()
