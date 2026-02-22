# RAGAI - RAG Application with Google Generative AI

A Retrieval Augmented Generation (RAG) application that ingests markdown documents, creates embeddings using Google Generative AI, and allows you to query them with intelligent responses.

## Prerequisites

Before running this application, ensure you have the following installed:

- **Python**: Version 3.9 or higher (Python 3.13.7)
- **pip**: Python package manager ((pip 26.0.1)) (comes with Python)
- **Git** (optional, for version control)

### Verify Python Installation

```bash
# Check Python version
python --version

# Check pip version
pip --version 
```

## Setup Instructions

### 1. Virtual Environment Setup

It's recommended to use a virtual environment to isolate project dependencies.

#### On Windows (PowerShell):

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# If you get an execution policy error, run:
# Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

#### On Windows (Command Prompt):

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate.bat
```

#### On macOS/Linux:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
```

### 2. Install Required Packages

Once the virtual environment is activated, install all required dependencies:

```bash
pip install -r requirements.txt
```

#### Packages Installed:

- **langchain** - LLM orchestration framework
- **langchain-community** - Community integrations
- **langchain-google-genai** - Google Generative AI integration
- **chromadb** - Vector database for embeddings
- **python-dotenv** - Environment variable management
- **tiktoken** - Token counting for LLMs
- **langchain-text-splitters** - Text splitting utilities

### 3. API Key Configuration

This application requires a **Google API Key** for the Generative AI service.

#### Get Your Google API Key:

1. Go to [Google AI Studio](https://aistudio.google.com/apikey)
2. Click "Create API Key"
3. Select your project or create a new one
4. Copy the generated API key

#### Set Up Environment Variables:

Create a `.env` file in the project root directory:

```bash
# Windows (PowerShell)
New-Item -Path . -Name ".env" -ItemType "file"

# Or manually create the file with your text editor
```

Add the following to your `.env` file:

```
GOOGLE_API_KEY=your_actual_api_key_here
OPENAI_API_KEY=your_openai_key_here_if_needed
```

**Important**: Never commit the `.env` file to version control. Add it to `.gitignore`:

```
.env
__pycache__/
venv/
chroma_db/
```

## Project Structure

- **config.py** - Configuration and environment variable loading
- **ingest.py** - Document ingestion and vector embedding creation
- **query.py** - Query interface for retrieving and generating answers
- **data/** - Directory containing markdown files to be ingested
- **chroma_db/** - Persistent vector database storage
- **requirements.txt** - Python dependencies

## How to Run

### Step 1: Activate Virtual Environment

```bash
# Windows PowerShell
.\venv\Scripts\Activate.ps1

# Windows Command Prompt
venv\Scripts\activate.bat

# macOS/Linux
source venv/bin/activate
```

### Step 2: Prepare Your Data

Place your markdown files in the `data/` directory. Example structure:

```
data/
├── sample.md
├── documentation.md
└── other-files.md
```

### Step 3: Ingest Documents

Process your markdown files and create embeddings:

```bash
python ingest.py
```

You should see output like:
```
Successfully embedded and saved to ChromaDB!
```

### Step 4: Query Your Documents

Ask questions about the ingested documents:

```bash
# Single word query
python query.py "What is Python?"

# Multi-word query (use quotes)
python query.py "Explain machine learning concepts"

# Complex query
python query.py "How do I set up a virtual environment?"
```

The application will:
1. Search the vector database for similar documents
2. Display the similarity score
3. Generate an answer using Google Generative AI
4. Show the response

## Testing

### Test 1: Verify Setup

```bash
# Test Python and packages
python -c "import langchain; import chromadb; print('All imports successful!')"
```

### Test 2: Document Ingestion

```bash
# Add a sample markdown file to data/ directory if not present
python ingest.py

# Verify chroma_db/ directory was created
dir chroma_db
```

### Test 3: Query Functionality

```bash
# Query with the sample document
python query.py "What is machine learning?"

# Expected output should include:
# 🔍 Top Similarity Score: [value]
# 🧠 Answer: [AI-generated response]
```

### Test 4: No Match Query

```bash
# Test with a query that shouldn't match
python query.py "Completely unrelated topic xyz123"

# Should return: "Answer not found"
```

## Configuration Options

Edit `config.py` to modify:

- **DATA_PATH** - Location of markdown files (default: `data`)
- **CHROMA_PATH** - Vector database storage location (default: `chroma_db`)

Edit `query.py` to modify:

- **SIMILARITY_THRESHOLD** - Minimum similarity score required (default: `0.5`)

## Troubleshooting

### Issue: "GOOGLE_API_KEY environment variable not set"

**Solution**: Ensure your `.env` file exists in the project root with your API key:
```
GOOGLE_API_KEY=your_key_here
```

### Issue: No markdown files found

**Solution**: Ensure you have `.md` files in the `data/` directory.

### Issue: "Module not found" errors

**Solution**: Verify virtual environment is activated and packages are installed:
```bash
pip list
```

### Issue: Slow embedding creation

**Solution**: This is normal for the first run. Embeddings are cached in the vector database for subsequent queries.

## Deactivate Virtual Environment

When finished, deactivate the virtual environment:

```bash
deactivate
```

## Additional Resources

- [LangChain Documentation](https://python.langchain.com/)
- [Google AI Studio](https://aistudio.google.com/)
- [Chroma Vector Database](https://www.trychroma.com/)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)

## License

[Add your license information here]

## Support

For issues or questions, please check the troubleshooting section or create an issue in your repository.
