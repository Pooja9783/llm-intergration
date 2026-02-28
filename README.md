# Resume LLM Assistant

An interactive Python tool that uses a Large Language Model (LLM) to read, search, and summarize resumes in various formats (TXT, PDF, DOCX). It allows users to query resumes with natural language commands.

---

## Table of Contents
1. [Description](#description)  
2. [Project Structure](#project-structure)  
3. [Setup](#setup)  
4. [Usage](#usage)  
5. [Dependencies](#dependencies)  
6. [Sample Data](#sample-data)  
7. [Demo Video](#demo-video)  
8. [License](#license)  

---

## Description
This project integrates a file management system with an LLM (Google Gemini) to automate resume processing tasks. Users can:

- Read all resumes from a folder  
- Search resumes by keywords  
- Generate summarized resume files  
- Handle multiple file formats (TXT, PDF, DOCX)  

The system uses `fs_tools.py` for file operations and `llm_file_assistant.py` to interact with the LLM.

---

## Project Structure
Resume-LLM-Assistant/
├─ llm_file_assistant.py # Main interactive script
├─ fs_tools.py # File system tools: read, write, search, list
├─ tools.py # Optional helper functions
├─ requirements.txt # Python dependencies
├─ README.md # Project documentation
├─ resumes/ # Sample resume files
├─ .env # API key and environment variables

## Setup
1. Clone the repository:
git clone <repository-url>
cd Resume-LLM-Assistant


2. Create and activate a virtual environment:
python -m venv venv
# Windows
.\venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

3. Install dependencies:
Python 3.10+
PyPDF2
python-docx
google-genai (or another LLM library)
python-dotenv
install with
pip install -r requirements.txt

4. Create a .env file and add your LLM API key:
GOOGLE_API_KEY=your_google_gemini_api_key
OPENAI_API_KEY=your_openai_api_key  # if using 

## Usage

### Run the LLM assistant:
python llm_file_assistant.py

## python llm_file_assistant.py
Read all resumes in the resumes folder
Find resumes mentioning Python experience
Create a summary file for resume_john_doe.pdf