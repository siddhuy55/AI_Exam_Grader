# 📝 AI Exam Grader: Handwritten Answer Recognition & Scoring System

An automated, AI-powered pipeline designed to read, transcribe, and evaluate handwritten student examination copies. By combining advanced **Handwriting Text Recognition (HTR)** and **Large Language Models (LLMs)**, this system acts as a digital teaching assistant, significantly reducing the time required to grade subjective, long-form answers.

## 🚀 The Problem It Solves
Teachers spend countless hours manually reviewing and grading handwritten assignments. While traditional OCR can handle typed text, evaluating messy cursive and grading paragraph-length answers for *meaning* requires a more intelligent approach. This project automates that workflow.

## ✨ Key Features
* **Multi-Format Ingestion:** Accepts student copies in PDF, JPEG, and PNG formats.
* **Advanced Vision Transcription:** Uses state-of-the-art vision models to extract handwritten characters, digits, and continuous cursive text.
* **Semantic Grading (NLP):** Evaluates transcribed answers against a teacher-provided rubric using LLMs, grading based on the accuracy of concepts rather than exact keyword matching.
* **Automated Scoring:** Tallies marks and exports the final grades organized by student ID/Roll Number.
* **FastAPI Backend:** A lightweight, high-performance API designed to handle asynchronous file uploads and AI processing.

## 🛠️ Tech Stack
* **Backend Framework:** FastAPI, Uvicorn, Python
* **Image Processing:** OpenCV, Pillow, pdf2image
* **AI / Machine Learning:** *[Note: Update these as we finalize the models]* (e.g., Hugging Face TrOCR, OpenAI/Gemini for semantic grading)

## ⚙️ How It Works (System Architecture)
1.  **Upload:** Teacher uploads scanned student copies via the API endpoint.
2.  **Pre-processing:** Documents are converted to standard image formats, deskewed, and segmented.
3.  **Transcription:** The HTR model converts handwriting into digital text strings.
4.  **Evaluation:** An LLM cross-references the student's text against the official answer key/rubric.
5.  **Output:** The system returns a structured response containing the transcribed text, the assigned score, and AI-generated feedback.

## 💻 Local Setup and Installation

**1. Clone the repository**
```bash
git clone [https://github.com/YOUR_USERNAME/AI_Exam_Grader.git](https://github.com/YOUR_USERNAME/AI_Exam_Grader.git)
cd AI_Exam_Grader