# 📚 Research Paper Summarizer & Q&A Assistant

An AI-powered web application that allows users to upload research papers in PDF format, generate summaries, and ask questions about the document's content.

Built using **Python**, **Streamlit**, **LangChain**, and **Groq LLMs**.

---

## 🥃 App Screenshots

<img width="1135" height="544" alt="image" src="https://github.com/user-attachments/assets/12a8e2aa-dd7f-4d34-9c91-48e437af817e" />

<img width="988" height="875" alt="image" src="https://github.com/user-attachments/assets/b60bf7cf-c62a-4638-9915-3696ca2fe2da" />

<img width="973" height="650" alt="image" src="https://github.com/user-attachments/assets/f1c7c942-25f0-44bb-b24f-48af62629034" />

## 🚀 Features

* 📄 Upload research papers in PDF format
* 🤖 AI-powered question answering
* 📝 Research paper summarization
* 🔍 Extracts text directly from PDFs
* ⚡ Fast inference using Groq's Llama 3.3 70B model
* 🌐 Simple Streamlit web interface

---

## 🛠️ Tech Stack

| Technology    | Purpose                         |
| ------------- | ------------------------------- |
| Python        | Core programming language       |
| Streamlit     | Web application framework       |
| LangChain     | LLM integration                 |
| Groq          | LLM inference                   |
| PyPDF         | PDF text extraction             |
| Python Dotenv | Environment variable management |

---

## 📂 Project Structure

```text
research-paper-summarizer/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
└── .env
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/AyushArya1709/research-paper-summarizer.git
cd research-paper-summarizer
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the virtual environment

#### Windows

```bash
.\.venv\Scripts\Activate.ps1
```

#### Linux / macOS

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

## ▶️ Running the Application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## 🧠 How It Works

1. Upload a research paper in PDF format.
2. The PDF text is extracted using PyPDF.
3. The extracted content is combined with the user's question.
4. The prompt is sent to Groq's Llama 3.3 70B model.
5. The model generates an answer based on the uploaded document.

---

## 💡 Example Questions

* What is the main contribution of this paper?
* Summarize the paper in simple terms.
* What methodology was used?
* What are the key findings?
* What datasets were used for evaluation?
* What are the limitations discussed by the authors?

---

## ⚠️ Current Limitations

This project currently sends the entire PDF content to the language model.

For very large documents, this approach may:

* Increase response time
* Increase token usage
* Hit model context limits

---

## 🔮 Future Improvements

* Retrieval-Augmented Generation (RAG)
* Document chunking
* Embeddings-based retrieval
* Vector database integration
* Source citations
* Multi-document support
* Chat history

---

## 📸 Demo

Add screenshots of the application here.

Example:

* Upload PDF interface
* Generated answer screen

---

## 👨‍💻 Author

**Ayush Arya**

GitHub: https://github.com/AyushArya1709

---

## 📜 License

This project is licensed under the MIT License.
