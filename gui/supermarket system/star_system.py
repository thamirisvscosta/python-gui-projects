import customtkinter as ctk
import os
from dotenv import load_dotenv

# Carrega as configurações do "cofre"
load_dotenv()

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Super Market Star System")
        #self.geometry("1040x640")
        # Adaptação para o Monitor (Windows 10)
        self.state('zoomed') 

        # Define um tamanho mínimo (opcional)
        self.minsize(1040, 640)

        # Configuração de Layout Responsivo
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        self.label_boas_vindas = ctk.CTkLabel(self, text="Sistema Star System Pronto!", font=("Poppins", 36))
        self.label_boas_vindas.pack(side="top",fill="x",)
        





if __name__ == "__main__":
    app = App()
    app.mainloop()
