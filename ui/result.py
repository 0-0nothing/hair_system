import customtkinter as ctk
import json

class ResultPage:
    def __init__(self, root, result):
        self.frame = ctk.CTkFrame(root)
        self.frame.pack(fill="both", expand=True)

        with open("data/care_plans.json") as f:
            plans = json.load(f)

        plan = plans[result]

        title = ctk.CTkLabel(self.frame, text="Your Care Plan", font=("Arial", 24))
        title.pack(pady=20)

        for section, items in plan.items():
            ctk.CTkLabel(self.frame, text=section.upper()).pack(pady=5)
            for item in items:
                ctk.CTkLabel(self.frame, text="• " + item).pack()