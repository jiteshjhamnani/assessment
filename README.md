# AccuKnox Assignment Submission

This repository contains my solutions for the AccuKnox assignment, covering API data retrieval, data processing & visualization, database operations, and a written section on LLM/AI architecture concepts.

**Author:** Jitesh Jhamnani

---

## Problem Statement 1

### 1. API Data Retrieval and Storage

I used the **Open Library REST API** to retrieve book information in JSON format. The **Python `requests`** library was used to communicate with the API.

The retrieved JSON data was processed to extract relevant attributes such as:

- Book title
- Author
- First publication year

The extracted data was then stored in a **SQLite** database named `books.db`.

I also used SQL filtering to perform simple analysis on the stored data, such as counting books published after a particular year.

📄 Code: [`problem1.py`](https://github.com/jiteshjhamnani/assessment/blob/main/problem1.py)

---

### 2. Data Processing and Visualization

I used a public student-score API that provides information for **2,000 students**. The API response contains multiple subject scores, including:

- Mathematics
- History
- Physics
- Chemistry
- Biology
- English
- Geography

The data was retrieved using Python's `requests` library and converted into a **Pandas DataFrame**.

The final visualization represents the average performance of students across different subjects.

📄 Code: [`problem2.py`](https://github.com/jiteshjhamnani/assessment/blob/main/problem2.py)

---

### 3. CSV Data Import to a Database

The input `users.csv` contains fields such as:

- Name
- Email

I used Python's built-in `csv` module to read the CSV file and `sqlite3` to create and manage the SQLite database, storing the data in `users.db`.

📄 Code: [`problem3.py`](https://github.com/jiteshjhamnani/assessment/blob/main/problem3.py)

---

### 4. Link to My Most Complex Python Code

For this section, I have provided my **Credit Card Default Prediction** project as an example of my more complex Python work. The project works with **30,000 customer records** and involves a complete machine-learning pipeline from exploratory data analysis to model evaluation.

📄 Code: [`01_EDA.ipynb`](https://github.com/jiteshjhamnani/Credit-Card-Default-Prediction/blob/main/notebooks/01_EDA.ipynb)

---

### 5. Link to My Most Complex Database Code

For the database component, I extended the Credit Card Default Prediction project by adding a separate SQL analysis layer.

📄 Code: [`analysis.sql`](https://github.com/jiteshjhamnani/Credit-Card-Default-Prediction/blob/main/sql/analysis.sql)

---

## Problem Statement 2

### 1. Self-Rating on LLM, Deep Learning, AI, ML

| Area | Rating | Description |
|---|---|---|
| LLM | B | I can code with some supervision. I've built and worked with LLM apps but still look things up or check with others on the trickier parts. |
| Deep Learning | A | I can code independently. |
| AI | A | I can code independently. |
| ML | A | I can code independently. |

---

### 2. Key Architectural Components of an LLM-Based Chatbot

The process starts at the **user interface** — whether a web dashboard, mobile app, or messaging platform — where someone submits a prompt. Once sent, a **backend API layer** (often built on frameworks like FastAPI or Flask) catches the request to handle authentication, manage session tracking, and orchestrate the rest of the pipeline.

Before anything reaches the model, the system handles **query processing and memory retrieval**. The backend cleans the input, evaluates the user's intent, and attaches recent conversation history or rolling summaries. This ensures the system retains conversational context, allowing it to interpret follow-up questions.

If the chatbot relies on private, internal, or frequently updated data, the backend triggers a **Retrieval-Augmented Generation (RAG)** workflow. The user's query is converted into a numerical vector embedding and matched against a **vector database** — such as Pinecone, FAISS, or Weaviate. Instead of relying on exact keyword matches, the database pulls relevant document chunks based on semantic meaning, finding the right source material even when the user phrases the question differently.

Finally, the backend packages the original question, system instructions, chat history, and retrieved reference data into a unified prompt and sends it to the **LLM**. The model processes the assembled context, generates a grounded response, and hands it back to the backend, which routes the text directly to the interface for the user to read.

---

### 3. Vector Databases

A vector database stores data as **embeddings**, which are lists of numbers that represent the meaning of a piece of text (or image, audio, etc.). Instead of searching by exact keywords, it searches by meaning, so it can find results that are similar in context even if the wording is different. This is why vector databases are used a lot with LLMs — to fetch relevant information from a large set of documents before the model answers.

**Hypothetical problem:** Say a company wants a chatbot that can answer employee questions using their internal HR policy documents (leave policy, expense rules, etc.) instead of a person having to read through PDFs.

**Choice:** I'd go with **Pinecone** for this. It's a managed/cloud vector database, so there's no infrastructure to set up or maintain, it scales well if the document set grows, and it has good documentation which makes it quick to get running. For a smaller side project or something that needs to run fully locally, I'd consider **Chroma** instead since it's lightweight, free, and easy to set up — but for a company-facing tool I'd rather have Pinecone's managed reliability.

---

## About Me

- **Name:** Jitesh Jhamnani
- **Resume:** [View Resume](https://drive.google.com/file/d/1yHAqZG-NEx-40DIrClgRUJnKsGM68ADh/view?usp=sharing)
- **Coding Profile:** [LeetCode](https://leetcode.com/u/Enthusiast_2004/)
- **GitHub:** [AccuKnox_Assignment](https://github.com/jiteshjhamnani/AccuKnox_Assignment)
