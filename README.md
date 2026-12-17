# AI-Based Simple Chatbot Using Python

## 1. Project Overview

The AI-Based Simple Chatbot is a beginner-level, text-based conversational application developed using Python 3.

The chatbot accepts user messages, identifies supported inputs, and provides appropriate predefined responses. It supports continuous conversation until the user chooses to exit.

This project demonstrates fundamental Python programming concepts and the basic working principles of conversational systems.

## 2. Project Objectives

- Understand the structure and workflow of a text-based chatbot.
- Apply Python variables, functions, and input/output operations.
- Use conditional statements to select appropriate responses.
- Implement loops for continuous conversation.
- Handle blank and unsupported user inputs.
- Practice testing and version control using Git and GitHub.

## 3. Key Features

- Personalized welcome message.
- User name input and validation.
- Recognition of different greetings.
- Predefined responses to common questions.
- Case-insensitive message handling.
- Empty message validation.
- Graceful handling of unsupported questions.
- Continuous conversation using a while loop.
- Multiple exit commands such as `exit`, `bye`, and `goodbye`.
- Personalized goodbye message.

## 4. Technologies Used

- Programming Language: Python 3
- Development Environment: Visual Studio Code
- Version Control: Git
- Repository Hosting: GitHub

### Python Concepts Used

- Variables and data types
- Input and output operations
- Functions
- Conditional statements (`if`, `elif`, `else`)
- While loops
- Lists
- String methods (`lower()`, `strip()`)
- Return statements

## 5. Project Structure

```text
Simple-Python-Chatbot/
|
|-- chatbot.py
|-- README.md
|-- requirements.txt
|-- .gitignore
|-- screenshots/
    |-- output.png
    |-- input_testing.png
    |-- name_validation.png
```

## 6. Development Environment Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/thanujadibbidi-ops/Simple-Python-Chatbot.git
```

### Step 2: Open the Project Folder

```bash
cd Simple-Python-Chatbot
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### Step 5: Run the Chatbot

```bash
python chatbot.py
```

No third-party Python packages are required for the original chatbot implementation.

## 7. Sample Execution Output

```text
Welcome to AI Chatbot!
Please enter your name: Thanu
Hello Thanu! How can I help you?

You: hello
Chatbot: Hello, Thanu! Nice to meet you.

You: how are you
Chatbot: I am fine, Thanu! Thank you for asking.

You: thank you
Chatbot: You are welcome!

You: goodbye
Chatbot: Goodbye, Thanu! Have a great day!
```



## 8. Screenshots

The following screenshots demonstrate the chatbot's execution and input validation:

- `output.png` – Normal chatbot conversation.
- `input_testing.png` – Blank and unsupported input handling.
- `name_validation.png` – Empty-name validation and exit command.

## 9. Learning Outcomes

- Understanding Python functions and program structure.
- Applying conditional statements.
- Implementing continuous conversation using loops.
- Handling different user inputs.
- Using string methods for input processing.
- Testing valid, blank, and unsupported inputs.
- Managing a project using Git and GitHub.

## 10. Future Enhancements

- Integrate an AI API for more intelligent responses.
- Develop a graphical user interface.
- Expand the chatbot's response capabilities.
- Explore natural language processing.

## 11. GitHub Repository

**Repository:** Simple-Python-Chatbot

**GitHub URL:**  
https://github.com/thanujadibbidi-ops/Simple-Python-Chatbot

## 12. Author

**Thanuja Dibbidi**

## 13. Project Status

Completed - Beginner-level Python chatbot implementation.
