# Python AI Chatbot – Rule-Based Conversation System

## 📌 Project Overview

This project is a simple rule-based AI chatbot developed using Python. It interacts with users through text-based commands and provides predefined responses based on the commands entered.

The chatbot demonstrates fundamental Python programming concepts, particularly **Control Flow, Loops, Conditional Statements, and Lists**.

This is a beginner-level project developed as part of my Python learning journey towards Artificial Intelligence, Machine Learning, and Data Science.

## 🎯 Objectives

- Understand how rule-based chatbots work.
- Practice conditional statements and loops.
- Implement user input handling.
- Store and manage conversation history.
- Understand how Python collections can be used in practical applications.

## ⚙️ Features

- Greets users by their name.
- Provides predefined responses to different commands.
- Supports case-insensitive command inputs.
- Displays available commands through a menu.
- Handles empty and unknown inputs.
- Maintains command and response history.
- Displays a numbered conversation history.
- Generates a conversation summary when the user exits.

## 💻 Available Commands

| Command | Description |
|---|---|
| `hello` | Greets the user |
| `about` | Provides information about the chatbot |
| `python` | Displays information about Python |
| `ai` | Explains Artificial Intelligence |
| `help` | Displays available commands |
| `exit` | Ends the conversation |

## 🧠 Python Concepts Implemented

This project covers the following Python concepts:

| Concept | Application |
|---|---|
| `if`, `elif`, `else` | Identifying commands and generating appropriate responses |
| Truthy and Falsy Values | Handling empty inputs |
| `while` loop | Maintaining continuous chatbot interaction |
| `for` loop | Displaying available commands and processing history |
| `range()` | Generating numbered menu options |
| `enumerate()` | Displaying numbered command history |
| `zip()` | Combining commands with their corresponding responses |
| `break` | Terminating the chatbot loop |
| `continue` | Skipping empty inputs |
| `pass` | Placeholder for future functionality |
| Lists | Storing commands and chatbot responses |
| List Operations | Appending and retrieving conversation history |

## ▶️ How to Run

1. Clone this repository.
2. Open the project folder in VS Code.
3. Run the following command in the terminal:

```bash
python ai_chatbot.py
```
Enter your name and start interacting with the chatbot.

## 📸 Sample Interaction

The following demonstrates a sample execution of the Python AI Chatbot, including user commands, chatbot responses, command history, and the final conversation summary.

```text
======================== Welcome to the Python AI Chatbot =============================
Hello Sanjay! Welcome to the Python AI Chatbot.

========== AVAILABLE COMMANDS ==========
1. hello
2. about
3. python
4. ai
5. help
6. exit

Enter a command (type 'help' for options): hello
Chatbot: Hello Sanjay! How can I help you today?

Enter a command (type 'help' for options): python
Chatbot: Python is a high-level, interpreted programming language known for its simplicity and readability.

Enter a command (type 'help' for options): ai
Chatbot: Artificial Intelligence (AI) is the simulation of human intelligence in machines that are programmed to think and learn like humans.

Enter a command (type 'help' for options): exit
Chatbot: Thank you for chatting. Goodbye!

===== CONVERSATION SUMMARY =====

User: Sanjay
Total commands entered: 4

========== Command History ==========
1. hello
2. python
3. ai
4. exit

========== CONVERSATION DETAILS ==========

User: hello
Chatbot: Hello Sanjay! How can I help you today?

User: python
Chatbot: Python is a high-level, interpreted programming language known for its simplicity and readability.

User: ai
Chatbot: Artificial Intelligence (AI) is the simulation of human intelligence in machines that are programmed to think and learn like humans.

User: exit
Chatbot: Thank you for chatting. Goodbye!

Chatbot session completed.
```

## 🚀 Future Improvements

Some features that could be implemented in future versions:

- Add more commands and responses.
- Implement keyword-based response matching.
- Introduce Natural Language Processing (NLP).
- Store conversations permanently using file handling.
- Integrate an AI model to generate dynamic responses.
- Add a graphical user interface.

## 📚 Learning Outcome

Through this project, I gained practical experience in:

- Implementing Python control flow.
- Managing user interactions.
- Working with lists and list operations.
- Processing multiple inputs using loops.
- Maintaining and displaying conversation history.
- Developing a basic rule-based chatbot.

## 👨‍💻 Author

**Sanjay Yedida**

B.Tech – Artificial Intelligence and Data Science

---

*This project is part of my journey towards learning Python, Artificial Intelligence, Machine Learning, and Data Science.*