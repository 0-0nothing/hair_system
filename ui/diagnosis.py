import customtkinter as ctk
import json
from logic.engine import calculate_result
from ui.result import ResultPage

class DiagnosisPage:
    def __init__(self, root):
        self.root = root
        self.frame = ctk.CTkFrame(root)
        self.frame.pack(fill="both", expand=True)

        with open("data/questions.json") as f:
            self.questions = json.load(f)

        self.index = 0
        self.answers = []

        self.question_label = ctk.CTkLabel(self.frame, text="", wraplength=600)
        self.question_label.pack(pady=40)

        self.buttons = []
        self.load_question()

    def load_question(self):
        q = self.questions[self.index]
        self.question_label.configure(text=q["question"])

        for btn in self.buttons:
            btn.destroy()

        self.buttons = []

        for option in q["options"]:
            btn = ctk.CTkButton(
                self.frame,
                text=option["text"],
                command=lambda o=option: self.answer(o)
            )
            btn.pack(pady=5)
            self.buttons.append(btn)

    def answer(self, option):
        self.answers.append(option["score"])
        self.index += 1

        if self.index >= len(self.questions):
            result = calculate_result(self.answers)
            self.frame.destroy()
            ResultPage(self.root, result)
        else:
            self.load_question()