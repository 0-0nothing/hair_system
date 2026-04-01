import customtkinter as ctk
from ui.home import HomePage

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

app = ctk.CTk()
app.geometry("900x600")
app.title("Hair System")

HomePage(app)

app.mainloop()