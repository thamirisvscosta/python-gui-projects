import customtkinter as ctk
import os
from dotenv import load_dotenv

# Carrega as configurações do "cofre"
load_dotenv()

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sistema Login Simples")
        self.geometry("300x500")
        #default for all initial functions, except the geometry.





if __name__ == "__main__":
    app = App()
    app.mainloop()
