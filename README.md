# 🇩🇪 Der Satz Ingenieur (The Phrase Engineer)

**Project's link:** [Click to acess the app](https://der-satz-ingenieur.streamlit.app/)

## 🔍 About the project

**Der Satz Ingenieur** is a web application designed to help German language learners (specifically at the A1 level) master the construction of senteces in the **Perfeck** (Past Tense).  

While many AI tools provide general translations, this app acts as a **specialized pedagogical tutor**. It challenges users with random noun-verb pairs and provides structured, color-coded feedback to help them visualize the syntax of German sentence structure.


## 📦 Technologies

- `Python`: Core programming language.
- `Streamlit`: Used for frontend and reactive state management.
- `Gemini 2.5 Flash API`: High-speed LLM used for granular linguistic analysis and JSON-formatted feedback.
- `Google GenAI SDK`: The latest library for seamless integration with Google's models.

## 🧮 Features

Here are some features included in the **Der Satz Ingenieur** app:

- **Dynamic Challenges**: Randomly selects a noun and a verb from a curated dictionary to prompt user creativity.
- **Visual Syntax Highlighting**: Uses a custom-built coloring system to differentiate parts of speech (Nominativ, Akkusativ, Dativ, etc.).
- **Intelligent Feedback**: Instead of just saying "right" or "wrong", the AI explains the grammatical reasoning behind the correction in Portuguese.

## 🧑🏻‍🍳 The Process

The concept for this website was born as a final project for my German A1 course. The goal was to merge my Computer Science background with my language studies, allowing me to practice both areas I interest.  

I focused on the **Perfekt** tense because it's one of the first major hurdles for A1 students— specifically understanding the position of the auxiliary verb (`haben / sein`) and the `Partizip II` at the end of the sentence. Additionally, the app helps practice article declension and gender classification, since the noun's gender is not provided, which are elements I personally find challenging.

I began by researching which AI model would best suit my project and how to implement its API. Then I thought about a simple frontend layout using **Streamlit** components (since I've had a previous experience using this library) that the user could intuitively interect. Also, I had to figure out how to handle Gemini's response: the backend uses a prompt that forces the AI to return a strict JSON schema, which the app then parses to build the interactive UI elements.

Finally, I transitioned from using a `.env` file to a `.streamlit/secrets.toml` configuration for secure API key management, enabling a safe deployment via **Streamlit Cloud**.

## 📚 What I Learned

During this project, I developed technical skills and a deeper understanding of integrating AI into functional applications.

### 🧠 API Integration & Prompt Engineering

I learned how to instantiate an AI client and, more importantly, how to use **Prompt Engineering** to constrain the model's output.

### 🔐 Security & Secret Management

I gained practical experience in application security. I learned the importance of never hardcoding credentials in source code and how to use environment variables and Streamlit Secrets to protect sensitive data like API keys, especially when deploying to public platforms like GitHub.

### 🎨 UX for Education (Creativity)

This project challenged me to think about **User Experience** from a student's perspective. I realized that a simple "Correct/Incorrect" message isn't enough for learning. I had to get creative with how to display grammar rules visually, using colors and bold text to make the complex "German sentence engine" easier to visualize and understand.

## 💭 How can it be improved?

- Add responsive layout for mobile devices.
- Integrate audio feedback for pronunciation practice.
- Implement difficulty levels (A1, A2, B1).
- Expand the database using an external JSON file or Database.
- Improve frontend layout.

## 🏃🏼‍➡️ Running Locally

To run the project in your local environment, follow these steps:

1. Clone the repository to your local machine.
2. Make sure you have Python installed.
3. Run `pip install -r requirements.txt` on the project`s root directory.
4. Run `streamlit run app.py`.
5. Open http://localhost:8501 in your web browser to view the app.  

**Note**: Create a `.streamlit/secrets.toml` file in the root directory and add your API key:  
```python
GEMINI_API_KEY = "your_key_here"
```

## 🍿 Video

[Gravação de tela de 2026-02-18 13-25-16.webm](https://github.com/user-attachments/assets/f0deb30c-65fb-4bc0-8813-d335f9f86003)

