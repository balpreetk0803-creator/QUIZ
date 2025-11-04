import tkinter as tk
from tkinter import messagebox

# -------------------------------
# QUIZ DATA
# -------------------------------
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["Paris", "London", "Rome", "Berlin"],
        "answer": "Paris"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["Python", "Java", "PHP", "All of the above"],
        "answer": "All of the above"
    },
    {
        "question": "Who developed Python?",
        "options": ["Dennis Ritchie", "James Gosling", "Guido van Rossum", "Elon Musk"],
        "answer": "Guido van Rossum"
    },
    {
        "question": "Which of these is a Python data type?",
        "options": ["int", "float", "str", "All of the above"],
        "answer": "All of the above"
    }
]

# -------------------------------
# GLOBAL VARIABLES
# -------------------------------
question_index = 0
score = 0

# -------------------------------
# FUNCTIONS
# -------------------------------
def load_question():
    """Load the current question and options."""
    question_label.config(text=f"Q{question_index + 1}. {questions[question_index]['question']}")
    for i, option in enumerate(questions[question_index]['options']):
        option_buttons[i].config(text=option, value=option)
    selected_option.set(None)

def check_answer():
    """Check if selected answer is correct."""
    global score, question_index
    answer = selected_option.get()
    if not answer:
        messagebox.showwarning("Warning", "Please select an answer!")
        return

    if answer == questions[question_index]["answer"]:
        score += 1

    question_index += 1

    if question_index < len(questions):
        load_question()
    else:
        show_result()

def show_result():
    """Display final score."""
    messagebox.showinfo("Quiz Completed", f"Your final score: {score}/{len(questions)}")
    save_score(score)
    root.destroy()

def save_score(score):
    """Save score to file."""
    with open("highscores.txt", "a") as file:
        file.write(f"Score: {score}/{len(questions)}\n")

# -------------------------------
# GUI SETUP
# -------------------------------
root = tk.Tk()
root.title("Python Quiz Game")
root.geometry("500x400")
root.config(bg="#f0f0f0")

title_label = tk.Label(root, text="🎯 Python Quiz Game", font=("Arial", 18, "bold"), bg="#f0f0f0", fg="blue")
title_label.pack(pady=20)

question_label = tk.Label(root, text="", font=("Arial", 14), bg="#f0f0f0")
question_label.pack(pady=10)

selected_option = tk.StringVar()
option_buttons = []

for i in range(4):
    btn = tk.Radiobutton(root, text="", variable=selected_option, value="", font=("Arial", 12),
                         bg="#f0f0f0", anchor="w")
    btn.pack(fill="x", padx=50, pady=5)
    option_buttons.append(btn)

next_button = tk.Button(root, text="Next", command=check_answer, font=("Arial", 12, "bold"), bg="green", fg="white")
next_button.pack(pady=20)

load_question()

root.mainloop()