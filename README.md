# 🧠 AI Hallucination Simulation and Mitigation Lab

An interactive Streamlit-based educational application designed to demonstrate how AI hallucinations occur and how they can be mitigated using Natural Language Processing (NLP) techniques.

---

## 📌 Project Goal

Large Language Models (LLMs) sometimes generate information that appears convincing but is factually incorrect. These incorrect generations are known as **AI Hallucinations**.

Since real hallucinations are unpredictable and difficult to reproduce consistently, this project intentionally simulates hallucinations by modifying factual information inside a copy of the original knowledge base.

The objective of this project is to help users understand:

* What AI hallucinations are.
* How incorrect information affects generated answers.
* How retrieval techniques can help recover correct information.
* The role of NLP techniques such as TF-IDF and Cosine Similarity in mitigating hallucinations.

---

## 🚀 Features

### ✅ User-defined Knowledge Base

Users provide their own paragraph or text as the source of truth.

### ✅ Hallucination Simulation

A duplicate copy of the original text is created and factual entities are intentionally modified.

### ✅ Named Entity Recognition (NER)

Important entities are extracted using **spaCy**.

Examples:

* PERSON
* DATE
* ORGANIZATION
* LOCATION

### ✅ Question Answering

The user asks questions based on the supplied paragraph.

### ✅ TF-IDF Vectorization

Text is converted into numerical representations using TF-IDF.

### ✅ Cosine Similarity Retrieval

Relevant sentences are retrieved based on similarity scores.

### ✅ Hallucination Detection

Answers generated from the hallucinated knowledge base are compared with answers retrieved from the original source.

### ✅ Retrieval-Based Correction

Correct information is recovered from the original knowledge base.

### ✅ Step-by-Step Visualization

The entire process is shown sequentially to help beginners understand how hallucinations and mitigation work.

---

## 🏗️ Project Pipeline

```text
User Knowledge Base
        ↓
Entity Extraction (spaCy)
        ↓
Hallucination Injection
        ↓
Question Input
        ↓
TF-IDF Vectorization
        ↓
Cosine Similarity Retrieval
        ↓
Hallucinated Answer
        ↓
Hallucination Detection
        ↓
Correct Answer Retrieval
```

---

## 🧰 Technologies Used

### Frontend

* Streamlit

### NLP

* spaCy

### Machine Learning

* Scikit-learn

  * TF-IDF Vectorizer
  * Cosine Similarity

### Data Processing

* Pandas

### Visualization

* Plotly

### Programming Language

* Python

---

## 📂 Project Structure

```text
AI_HALLUCINATION_V2/

│── app.py
│── entity_extractor.py
│── hallucination_injector.py
│── question_answerer.py
│── visualizer.py
│── fact_checker.py
│── requirements.txt
│── README.md
│── .gitignore
```

---

## ⚠️ Note

This project intentionally injects factual errors to simulate hallucinations.

The goal is educational and explanatory. Real-world AI hallucinations are often unpredictable and cannot always be reproduced deterministically.

---

## 🔮 Future Improvements

* Embedding Visualization
* Vector Database Integration
* RAG using LangChain
* Confidence Scoring
* Support for LLM APIs
* Interactive Explainability Dashboard

---

## 👨‍💻 Author

**Subham Jha**

B.Tech Computer Science Engineering
KIIT University

---

## ⭐ Purpose

This project was built to help students and beginners understand AI hallucinations and explore practical techniques used to reduce them.
