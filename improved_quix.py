import tkinter as tk
import requests
import json
import random


class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("General Knowledge Quiz: Test Your Knowledge!")
        self.root.geometry("500x400")

        container = tk.Frame(root)
        container.pack(fill="both", expand=True)

        bold_font = ("Helvetica", 16, "bold")

        # Frames
        self.Main_screen = tk.Frame(container)
        self.Geography = tk.Frame(container)
        self.Science = tk.Frame(container)
        self.Computer = tk.Frame(container)

        for frame in (self.Main_screen, self.Geography, self.Science, self.Computer):
            frame.grid(row=0, column=0, sticky="nsew")
        
        self.show_frame(self.Main_screen)
        # ===== Main Screen =====
        tk.Label(self.Main_screen, text="Choose which quiz you want to play:", font=bold_font).pack(pady=20)

        tk.Button(self.Main_screen, text="Geography", command=lambda: self.show_frame(self.Geography)).pack(pady=5)
        tk.Button(self.Main_screen, text="Science", command=lambda: self.show_frame(self.Science)).pack(pady=5)
        tk.Button(self.Main_screen, text="Computer", command=lambda: self.show_frame(self.Computer)).pack(pady=5)

        # ===== Geography Screen =====
        tk.Label(self.Geography, text="Geography - Capitals, Facts, Flags", font=bold_font).pack(pady=20)
        tk.Button(self.Geography, text="Start Quiz", command=lambda: self.Fetch_data(self.Geography,category=22)).pack(pady=20)
        tk.Button(self.Geography, text="Back", command=lambda: self.show_frame(self.Main_screen)).pack(pady=10)

        # ===== Science Screen =====
        tk.Label(self.Science, text="Science & Nature", font=bold_font).pack(pady=20)
        tk.Button(self.Science, text="Start Quiz", command=lambda: self.Fetch_data(self.Science, category=17)).pack(pady=20)
        tk.Button(self.Science, text="Back", command=lambda: self.show_frame(self.Main_screen)).pack(pady=10)

        # ===== Computer Screen =====
        tk.Label(self.Computer, text="Computer", font=bold_font).pack(pady=20)
        tk.Button(self.Computer, text="Start Quiz", command=lambda: self.Fetch_data(self.Computer, category=18)).pack(pady=20)
        tk.Button(self.Computer, text="Back", command=lambda: self.show_frame(self.Main_screen)).pack(pady=10)
        
    def show_frame(self,frame):
            frame.tkraise()

    # ===== Fetch Data from API =====
    def Fetch_data(self, frame, category):  # default Geography
     url = f"https://opentdb.com/api.php?amount=10&category={category}&type=multiple"
     response = requests.get(url).json()

    # Check if results exist
     if "results" not in response or not response["results"]:
        for widget in frame.winfo_children():
            widget.destroy()
        tk.Label(frame, text="⚠️ No questions available for this category. Try again later.", fg="red").pack(pady=20)
        tk.Button(frame, text="Back to Menu", command=lambda: self.show_frame(self.Main_screen) ).pack(pady=10)
        return  # ✅ exit only if no results

    # Otherwise, process normally
     questions = response["results"]

    # Save locally
     with open("questions.json", "w", encoding="utf-8") as f:
        json.dump(questions, f, indent=4, ensure_ascii=False)

    # Pick one random question
     q = random.choice(questions)
     self.Creating_label(frame, q, category)

    # ===== Display Question =====
    def Creating_label(self, frame, question_data,category):
        c=category
        for widget in frame.winfo_children():
            widget.destroy()
     
        tk.Label(frame, text=question_data["question"], font=("Arial", 14), wraplength=400).pack(pady=10)

        options = [question_data["correct_answer"]] + question_data["incorrect_answers"]
        random.shuffle(options)

        selected = tk.StringVar()

        for option in options:
            tk.Radiobutton(frame, text=option, variable=selected, value=option).pack(anchor="w")

        result_label = tk.Label(frame, text="")
        result_label.pack(pady=5)

        def Check_answer():
            if selected.get() == question_data["correct_answer"]:
                result_label.config(text=f"{question_data['correct_answer']} ✅ Correct", fg="green")
            else:
                result_label.config(text=f"❌ Wrong! Correct: {question_data['correct_answer']}", fg="red")

        tk.Button(frame, text="Submit", command=Check_answer).pack(pady=10)

        # Next Question Button
        tk.Button(frame, text="Next Question", command=lambda: self.Fetch_data(frame,category=c)).pack(pady=5)

        # Back to menu
        tk.Button(frame, text="Back to Menu", command=lambda:  self.show_frame(self.Main_screen)).pack(pady=5)


if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
