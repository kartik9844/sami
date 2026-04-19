# ContentCraft AI (CLI Version)

ContentCraft AI is a non-UI, CLI-based Personalised Social Media Caption Generator. It uses a Retrieval-Augmented Generation (RAG) architecture powered by LangChain, ChromaDB, and the Google Gemini API to generate tailored content for multiple social media platforms based on a specific company profile.

## 🚀 How It is Built

The project follows a standard RAG pipeline structure and consists of four main scripts:

*   **`prompts.py`**: Holds standard LangChain `PromptTemplate` strings tailored to generate outputs for YouTube (titles & descriptions), Instagram (with exactly 15 hashtags), and Facebook.
*   **`rag_pipeline.py`**: The central brain of the application. It initialises HuggingFace embeddings (`all-MiniLM-L6-v2`), manages the local persistent vector store (ChromaDB), and connects to the Gemini model (`gemini-2.5-flash-lite`). It handles document chunking (using `RecursiveCharacterTextSplitter`), embedding, vector similarity search, and invoking the LLM with formatting.
*   **`ingest.py`**: The script responsible for reading company profile text files from the `profiles/` folder, clearing any existing ChromaDB index, and embedding the fresh content into the vector store.
*   **`query.py`**: The interactive CLI runner that accepts a user prompt (the video idea), passes it through the RAG pipeline to generate context-aware content across all 4 configurations, and outputs it gracefully back to the terminal.

### Tech Stack
*   **Python:** 3.10+
*   **Framework:** LangChain (`langchain`, `langchain-huggingface`, `langchain-chroma`)
*   **Local Vector Database:** ChromaDB
*   **Embeddings:** Sentence Transformers (`all-MiniLM-L6-v2`) via HuggingFace
*   **LLM Provider:** Google Gemini API (`gemini-2.5-flash-lite`)
*   **Environment Variables:** `python-dotenv`

---

## 🛠️ Setup & Installation

Follow these instructions to configure and run the application on your machine.

### 1. Create and Activate a Virtual Environment
It is highly recommended to isolate the project dependencies using `venv`.

**Windows:**
```powershell
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install the Required Dependencies
Install all the necessary packages listed in the `requirements.txt` file.
```bash
pip install -r requirements.txt
```
*(Note: On the first run, the local embedding model (~90MB) will be downloaded automatically.)*

### 3. Add your Gemini API Key
1. Open the `.env` file located in the root of the project.
2. Replace `your_google_api_key_here` with your actual Google Gemini API Key.
   ```
   GOOGLE_API_KEY=AIzaSy...
   ```

---

## ▶️ Running the Project

The application runs in two distinct steps.

### Step 1: Indexing the Profile
Before querying, you must store your company context into the local database mappings.
A demo file is already located at `profiles/sample.txt`.

Run the ingestion script:
```bash
python ingest.py
```
**Expected Output:**
```text
Initialize RAG Pipeline...
Profile loaded successfully
Chunks stored: X
```
*This step converts your text into embeddings and persists them locally into a new folder called `chroma_db/`.*

### Step 2: Generating Content
Once the database is populated, you can query your application for tailored content ideas.

Run the query script:
```bash
python query.py
```
You will be greeted with a prompt:
```text
Enter your video idea: 
```

**Alternative Method (Direct Argument):**
You can also run the script and provide the prompt inline to skip the interactive input block:
```bash
python query.py "How our college uses AI in final year projects"
```

### Example Usage Result
The application retrieves the highest matches from the context profile and instructs Gemini to formulate a highly tailored output printed directly into your CLI, typically formatting beautifully like this:

```text
Generating content... (This may take a few seconds)

=== YOUTUBE TITLES ===
1. [Generated Title 1]
2. [Generated Title 2]
3. [Generated Title 3]

=== DESCRIPTION ===
[150-200 words tailored youtube description...]

=== INSTAGRAM ===
[Fun description with emojis]
#Hashtag1 #Hashtag2 ... #Hashtag15

=== FACEBOOK ===
[Professional post designed for community discussion...]
```
