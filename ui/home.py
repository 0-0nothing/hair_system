import customtkinter as ctk
from ui.diagnosis import DiagnosisPage
import json

class HomePage:
    def __init__(self, root):
        self.root = root
        self.frame = ctk.CTkFrame(root)
        self.frame.pack(fill="both", expand=True)

        title = ctk.CTkLabel(self.frame, text="Hair System", font=("Arial", 28))
        title.pack(pady=20)

        self.load_content()

        start_btn = ctk.CTkButton(self.frame, text="Start Diagnosis", command=self.start)
        start_btn.pack(pady=20)

    def load_content(self):
        with open("data/content.json") as f:
            data = json.load(f)

        for section, items in data.items():
            label = ctk.CTkLabel(self.frame, text=section.upper(), font=("Arial", 18))
            label.pack(pady=5)

            for item in items:
                ctk.CTkLabel(self.frame, text="• " + item).pack()

    def start(self):
        self.frame.destroy()
        DiagnosisPage(self.root)