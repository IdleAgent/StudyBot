# 🤖 StudyBot – AI Powered Study Assistant

StudyBot is a **Generative AI chatbot** designed to answer study-related questions and maintain conversation history for users.
It leverages modern AI frameworks and cloud databases to provide contextual responses and store chat interactions.

This project was built during a **Generative AI Chatbot Bootcamp organized by DevTown in collaboration with Microsoft Student Chapter and GDG VIT-AP.**

---

# 🚀 Features

• AI-powered chatbot for study-related queries
• Context-aware responses using conversation history
• Persistent chat storage using MongoDB
• REST API built with FastAPI
• Scalable backend architecture

---

# 🛠 Tech Stack

**Backend**

* Python
* FastAPI

**AI Framework**

* LangChain

**Database**

* MongoDB Atlas

**Tools**

* Uvicorn
* Git & GitHub

---

# 📂 Project Structure

StudyBot
│
├── app.py               # FastAPI server
├── database.py          # MongoDB connection
├── models.py            # Request/response models
├── requirements.txt     # Project dependencies
└── README.md

---

# ⚙️ Installation & Setup

### 1️⃣ Clone the repository

git clone https://github.com/IdleAgent/StudyBot

### 2️⃣ Navigate to project

cd StudyBot

### 3️⃣ Create virtual environment

python -m venv venv

### 4️⃣ Activate environment

Windows

venv\Scripts\activate

### 5️⃣ Install dependencies

pip install -r requirements.txt

### 6️⃣ Run the server

uvicorn app:app --reload

---

# 📡 API Endpoint

POST /StudyBot

Example Request

{
"user_id": "123",
"message": "Explain Operating System"
}

Example Response

{
"response": "An operating system is system software that manages computer hardware and software resources."
}

---

# 🎯 Learning Outcomes

This project helped me learn:

• Building AI applications using LangChain
• Developing REST APIs using FastAPI
• Managing cloud databases with MongoDB Atlas
• Structuring scalable backend projects

---

# 👨‍💻 Author

Preet Deshbhratar

GitHub
https://github.com/IdleAgent

LinkedIn
(Add your LinkedIn profile link)

---

# 📄 License

This project is licensed under the MIT License.
