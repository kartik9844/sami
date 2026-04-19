import sys
import os
from rag_pipeline import RAGPipeline

def main():
    pipeline = RAGPipeline()
    
    video_idea = ""
    # Check if a predefined variable or argument is passed
    if len(sys.argv) > 1:
        video_idea = " ".join(sys.argv[1:])
    else:
        video_idea = input("Enter your video idea: ").strip()
        
    if not video_idea:
        print("Video idea is required.")
        return
        
    print("\nGenerating content... (This may take a few seconds)\n")
    
    try:
        results = pipeline.generate_all_content(video_idea)
        
        print("=== YOUTUBE TITLES ===")
        print(results["youtube_titles"].strip())
        print()
        
        print("=== DESCRIPTION ===")
        print(results["youtube_description"].strip())
        print()
        
        print("=== INSTAGRAM ===")
        print(results["instagram"].strip())
        print()
        
        print("=== FACEBOOK ===")
        print(results["facebook"].strip())
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
