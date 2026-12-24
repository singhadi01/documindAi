# 📄 DocuMind AI
### Intelligent PDF Analysis & Conversational AI using RAG

DocuMind AI is an AI-powered document analysis application built using Python, LangChain, ChromaDB, Streamlit, and Generative AI.

It allows users to upload PDF documents, extract information, ask questions in natural language, and receive intelligent, context-aware answers using Retrieval-Augmented Generation (RAG).

The application combines semantic search, vector embeddings, and Large Language Models (LLMs) to provide an interactive document-question-answering experience.

---

## 🚀 Key Features

### 📂 1. PDF Document Upload
- Upload PDF documents through an interactive interface.
- Extract text using PyPDFLoader.
- Automatically process documents for semantic search.
- Handle empty PDFs and documents without readable text.

### 🧠 2. AI-Powered Question Answering
- Ask natural-language questions about uploaded documents.
- Retrieve relevant document content using semantic similarity search.
- Generate contextual answers using an LLM.
- Support follow-up questions using conversation history.

### 🔍 3. Retrieval-Augmented Generation (RAG)
- Extract text from PDF documents.
- Divide documents into smaller chunks.
- Generate vector embeddings.
- Store embeddings in ChromaDB.
- Retrieve relevant chunks for user questions.
- Generate answers using retrieved document context.

### 📊 4. Document Statistics
Displays:
- Total pages
- Total words
- Total document chunks

### 📖 5. PDF Preview
- View uploaded PDFs directly inside the application.
- Read documents alongside AI-generated answers.
- Download the uploaded PDF.

### 💬 6. Conversational AI
- Interactive chat interface.
- Session-based conversation history.
- Context-aware follow-up questions.
- Clear chat functionality.
- Start a new conversation without uploading the document again.

### 🎯 7. Query Similarity Score
- Displays a similarity percentage for each question.
- Uses cosine distance from ChromaDB.
- Helps indicate how closely the retrieved content matches the question.

**Note:** The similarity score is a retrieval relevance heuristic, not a measure of answer accuracy or model confidence.

### 🌗 8. Light and Dark Theme
- Supports light and dark modes.
- Custom Streamlit styling.
- Three-panel application layout.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend programming |
| Streamlit | Frontend interface |
| LangChain | RAG orchestration |
| PyPDFLoader | PDF text extraction |
| RecursiveCharacterTextSplitter | Document chunking |
| Amazon Titan Embeddings V2 | Text embedding model |
| ChromaDB | Vector database |
| OpenAI-compatible GenAI API | LLM and embedding endpoint integration |
| ChatOpenAI | LLM integration |
| PromptTemplate | Prompt engineering |
| StrOutputParser | Response formatting |
| python-dotenv | Environment variable management |
| streamlit-pdf-viewer | PDF preview |

---

## 🏗️ Project Architecture

DocuMind AI follows a Retrieval-Augmented Generation architecture consisting of two major stages.

### Stage 1: Document Indexing

1. User uploads a PDF.
2. PyPDFLoader extracts text.
3. RecursiveCharacterTextSplitter divides the text into chunks.
4. Amazon Titan Embeddings converts chunks into vectors.
5. ChromaDB stores the vector embeddings.

### Stage 2: Retrieval and Generation

1. User submits a question.
2. The question is converted into a vector embedding.
3. ChromaDB performs similarity search.
4. The top 3 relevant document chunks are retrieved.
5. Retrieved context and recent conversation history are passed to the LLM.
6. The LLM generates an answer.
7. Streamlit displays the answer and similarity score.

### Architecture Diagram

```text
                    DOCUMIND AI
                         |
                         v
                 Streamlit Frontend
                         |
                         v
                    Upload PDF
                         |
                         v
                    PyPDFLoader
                         |
                         v
                  Text Extraction
                         |
                         v
             RecursiveCharacterTextSplitter
                         |
                         v
                  Document Chunks
                         |
                         v
                Amazon Titan Embeddings
                         |
                         v
                     ChromaDB
                  Vector Database
                         |
                         |
                 User Question
                         |
                         v
                 Similarity Search
                         |
                         v
                Top 3 Relevant Chunks
                         |
                         v
                 Prompt Engineering
                         |
                         v
                Conversation History
                         |
                         v
                  Generative AI LLM
                         |
                         v
                 Generated Response
                         |
                         v
                 Streamlit Chat UI
```

---

## 📁 Project Structure

```text
DocuMind-AI/
│
├── backend.py
│   └── Document processing and RAG backend
│
├── frontend.py
│   └── Streamlit user interface
│
├── requirements.txt
│   └── Python dependencies
│
├── .env
│   └── API credentials (create locally)
│
└── README.md
    └── Project documentation
```

**Note:** The `.env` file must be created locally and should never be committed to GitHub.

---

## ⚙️ Backend Implementation

The backend is implemented in `backend.py`.

It handles document processing, embeddings, vector storage, retrieval, and response generation.

### 1. Model Initialization

Function:

```python
get_models()
```

Responsibilities:

- Load environment variables.
- Initialize the embedding model.
- Initialize the chat model.
- Configure the GenAI API endpoint.

Embedding model:

```python
amazon.titan-embed-text-v2:0
```

The model is accessed through the configured OpenAI-compatible embeddings endpoint.

### 2. Document Processing

Function:

```python
process_document(pdf_bytes)
```

Responsibilities:

- Create a temporary PDF file.
- Extract PDF content.
- Split documents into chunks.
- Generate embeddings.
- Store vectors in ChromaDB.
- Calculate document statistics.
- Remove the temporary PDF file.

### 3. Text Chunking

The application uses:

```python
RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=100
)
```

Configuration:

| Parameter | Value |
|-----------|-------|
| Chunk Size | 1000 characters |
| Chunk Overlap | 100 characters |
| Splitting Strategy | Recursive character splitting |

Chunk overlap helps preserve context between adjacent document sections.

### 4. Vector Database

The application uses ChromaDB for vector storage and similarity search.

Configuration:

```python
collection_metadata={
    "hnsw:space": "cosine"
}
```

Each processed document receives a uniquely named collection.

### 5. Document Retrieval

The application creates an MMR retriever:

```python
vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 5}
)
```

However, the current question-answering implementation uses:

```python
vectorstore.similarity_search_with_score(
    question,
    k=3
)
```

Therefore, the actual answer-generation workflow retrieves the top 3 chunks using similarity search.

The MMR retriever is initialized but not currently used during answer generation.

### 6. Answer Generation

Function:

```python
answer_question(
    question,
    vectorstore,
    messages
)
```

Responsibilities:

- Retrieve relevant document chunks.
- Calculate a similarity score.
- Include recent conversation history.
- Construct the LLM prompt.
- Generate an answer.
- Return the answer and similarity percentage.

The application uses LangChain Expression Language (LCEL):

```python
chain = PROMPT | llm | StrOutputParser()
```

This connects prompt formatting, model execution, and response parsing.

---

## 🎨 Frontend Implementation

The frontend is developed using Streamlit.

File:

```text
frontend.py
```

The application contains three major panels.

### Left Panel: Document Controls

Includes:

- PDF uploader
- Process Document button
- Light/Dark theme toggle
- Document statistics
- Document processing status
- New Conversation button
- Clear Chat button

### Middle Panel: Document Viewer

Includes:

- PDF preview
- PDF download
- Document placeholder before uploading

The PDF preview is implemented using:

```python
from streamlit_pdf_viewer import pdf_viewer
```

### Right Panel: AI Chat

Includes:

- User questions
- AI-generated answers
- Conversation history
- Query similarity scores
- Chat input
- Loading indicators

---

## 💾 Session State Management

Streamlit session state is used to maintain application information during the current session.

Important session variables:

| Variable | Purpose |
|----------|---------|
| messages | Conversation history |
| vectorstore | ChromaDB vector store |
| retriever | Configured MMR retriever |
| chunks | Document chunks |
| pdf_bytes | Uploaded PDF content |
| pdf_name | Uploaded filename |
| total_words | Document word count |
| total_pages | Document page count |
| similarity_score | Latest similarity score |
| processed | Document processing status |
| dark_mode | Theme preference |
| collection_name | ChromaDB collection name |

Conversation history is maintained during the current Streamlit session.

The last 10 messages are included in the LLM prompt.

---

## 🎯 Similarity Score Calculation

DocuMind AI calculates query similarity using the cosine distance returned by ChromaDB.

Formula:

```python
similarity = max(
    0.0,
    min(
        100.0,
        (1.0 - min(distance for _, distance in results)) * 100.0
    )
)
```

### Example

Suppose the best retrieved document chunk has a cosine distance of:

```text
0.18
```

Then:

```text
Similarity = (1 - 0.18) × 100

Similarity = 82%
```

The application displays:

```text
🎯 Query Similarity: 82.00%
```

### Important

This percentage represents a heuristic based on the closest retrieved document chunk.

It does not guarantee that the generated answer is correct.

---

## 📦 Installation Guide

### Prerequisites

Before running the application, ensure you have:

- Python installed
- VS Code or another Python IDE
- pip package manager
- Access to an authorized GenAI API endpoint
- API credentials
- A compatible chat model and embedding model

Python 3.12 is a reasonable starting point, although compatibility with the complete pinned dependency list should be verified.

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
```

Navigate to the project directory:

```bash
cd DocuMind-AI
```

Replace the placeholder with your actual GitHub repository URL.

### Step 2: Create a Virtual Environment

For Windows:

```bash
python -m venv venv
```

Activate:

```powershell
.\venv\Scripts\Activate.ps1
```

For Linux/macOS:

```bash
python3 -m venv venv
```

Activate:

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

The supplied requirements file contains a full pinned environment snapshot, including packages not directly used by this application.

If installation fails, check the compatibility of the pinned packages with your Python version.

### Step 4: Configure Environment Variables

Create a `.env` file in the project root.

Add:

```env
GENAI_API_KEY=your_api_key
GENAI_BASE_URL=https://your-authorized-api-endpoint
GENAI_MODEL=your-chat-model-name
```

Replace these placeholders with your actual authorized endpoint configuration.

The configured endpoint must support the chat model and the Amazon Titan embedding model identifier used by the backend.

### Step 5: Run the Application

Execute:

```bash
streamlit run frontend.py
```

The application will start in your browser.

Default local address:

```text
http://localhost:8501
```

---

## 📖 How to Use DocuMind AI

### Step 1: Upload a PDF

Click the PDF upload option and select a document.

### Step 2: Process the Document

Click:

```text
Process Document
```

The application extracts text, creates chunks, generates embeddings, and initializes the vector database.

### Step 3: View Document Statistics

After processing, the application displays:

- Total pages
- Total words
- Total chunks

### Step 4: Preview the PDF

The uploaded document appears in the Document Viewer panel.

### Step 5: Ask Questions

Example questions:

```text
Summarize this document.
```

```text
What are the key findings?
```

```text
Explain the main concepts.
```

```text
List the important points.
```

```text
What are the conclusions mentioned in the PDF?
```

### Step 6: Review AI Responses

The application displays:

- AI-generated response
- Query similarity percentage

### Step 7: Continue the Conversation

Ask follow-up questions.

The application includes recent conversation history when generating subsequent answers.

---

## 🔐 Security Considerations

The application includes several basic security practices:

- API credentials are loaded from environment variables.
- Temporary PDF files are deleted after processing.
- Uploaded document content is treated as reference material rather than instructions.
- The prompt discourages fabricated document information.
- The application distinguishes document-based answers from general-knowledge responses.

### Important Security Notes

Document content is transmitted to the configured embedding endpoint during indexing.

Retrieved document context and user questions are transmitted to the configured chat endpoint.

Before uploading confidential documents, verify your organization's data handling and security policies.

The current application does not implement:

- User authentication
- Role-based access control
- Document encryption management
- Explicit document retention policies
- API rate limiting

### Recommended .gitignore

Create a `.gitignore` file:

```gitignore
venv/
.venv/
.env
__pycache__/
*.pyc
.pytest_cache/
.streamlit/secrets.toml
```

Never upload API keys or other credentials to a public repository.

---

## ⚠️ Current Limitations

### 1. Scanned PDF Support

The application extracts embedded text using PyPDFLoader.

Image-only scanned documents may require OCR.

OCR is not currently implemented.

### 2. MMR Retrieval

The application initializes an MMR retriever but uses similarity search for answer generation.

### 3. Similarity Score

The similarity percentage is a retrieval heuristic, not a calibrated confidence score.

### 4. Source Citations

The current application does not display verified page-level citations alongside generated answers.

### 5. Conversation Persistence

Conversation history is maintained in Streamlit session state.

Persistent conversation storage is not implemented.

### 6. PDF Upload Limits

The application does not implement a custom PDF file-size or page-count limit.

### 7. General Knowledge Fallback

When document context is insufficient, the prompt allows the model to answer using general knowledge, provided it identifies the answer as not originating from the uploaded document.

---

## 🔮 Future Enhancements

Planned or potential improvements include:

- Multiple PDF uploads
- Multi-document question answering
- OCR support for scanned PDFs
- Page-level source citations
- Persistent conversation history
- Exportable chat conversations
- Document-only answering mode
- Improved retrieval evaluation
- Better similarity score interpretation
- Document summarization workflows
- User authentication
- Cloud deployment
- API-based backend architecture
- Improved error handling and monitoring

These are potential enhancements and are not implemented in the current version.

---

## 🧪 Testing Recommendations

Before deploying the application, verify:

- PDF upload functionality
- PDF text extraction
- Document chunking
- Embedding generation
- ChromaDB initialization
- Similarity search
- LLM response generation
- Conversation history
- PDF preview
- PDF download
- Theme switching
- Chat reset functionality
- API error handling

Automated tests are not included in the supplied project files.

---

## 🧩 Concepts Demonstrated

This project demonstrates practical experience with:

- Generative AI
- Retrieval-Augmented Generation
- Large Language Models
- LangChain
- LangChain Expression Language
- Prompt Engineering
- Vector Databases
- Semantic Search
- Text Embeddings
- Document Chunking
- Conversational AI
- Streamlit
- Python Application Development

---

## 👨‍💻 Author

**Aditya Singh**

Senior Software Engineer

**Project:** DocuMind AI

**Focus Areas:**
- Generative AI
- Retrieval-Augmented Generation
- Python
- LangChain
- Vector Databases
- AI Application Development

---

## 📜 License

No license has been specified for this project.

Add an appropriate license after confirming ownership and redistribution permissions.

---

## ⭐ Project Summary

DocuMind AI demonstrates how Retrieval-Augmented Generation can be used to build an intelligent document-question-answering application.

By combining LangChain, Amazon Titan embeddings, ChromaDB, Streamlit, and an OpenAI-compatible GenAI endpoint, the project provides a practical implementation of document indexing, semantic retrieval, and conversational question answering.

The project showcases the integration of document processing, vector search, prompt engineering, and Generative AI into a single interactive application.

---

### ⭐ DocuMind AI
**Transforming PDF Documents into Interactive Knowledge with Generative AI.**
