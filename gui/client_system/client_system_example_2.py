import customtkinter as ctk

class StarSystemApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 1. Configuração da Janela (Windows 10)
        self.title("Star System - Cadastro com Dark/Light Mode")
        self.state('zoomed')
        self.minsize(1000, 600)

        # 2. Configuração do Grid Principal
        self.grid_columnconfigure(0, weight=1) 
        self.grid_columnconfigure(1, weight=3) 
        self.grid_rowconfigure(0, weight=1)

        # --- QUADRADO 1: AREA DE CADASTRO (Lado Esquerdo) ---
        self.frame_cadastro = ctk.CTkFrame(self, corner_radius=15)
        self.frame_cadastro.grid(row=0, column=0, padx=(20, 10), pady=20, sticky="nsew")

        # --- SELETOR DE TEMA (O NOVO COMPONENTE) ---
        self.tema_var = ctk.StringVar(value="on") # Inicia como "on" (Dark)
        self.switch_tema = ctk.CTkSwitch(
            self.frame_cadastro, 
            text="Modo Escuro", 
            command=self.toggle_tema,
            variable=self.tema_var, 
            onvalue="on", 
            offvalue="off"
        )
        self.switch_tema.pack(pady=(20, 10), padx=20, anchor="w") # anchor="w" alinha à esquerda

        # Título
        self.lbl_titulo = ctk.CTkLabel(self.frame_cadastro, text="Novo Cadastro", font=("Arial", 20, "bold"))
        self.lbl_titulo.pack(pady=10, padx=20)

        # Campos de entrada
        self.entry_nome = ctk.CTkEntry(self.frame_cadastro, placeholder_text="Nome do Cliente", width=250)
        self.entry_nome.pack(pady=10)

        self.btn_salvar = ctk.CTkButton(self.frame_cadastro, text="Salvar Cliente", fg_color="green")
        self.btn_salvar.pack(pady=30)

        # --- QUADRADO 2: AREA DE LISTAGEM (Lado Direito) ---
        self.frame_lista = ctk.CTkFrame(self, corner_radius=15)
        self.frame_lista.grid(row=0, column=1, padx=(10, 20), pady=20, sticky="nsew")

        self.lbl_lista = ctk.CTkLabel(self.frame_lista, text="Base de Dados Star System", font=("Arial", 18))
        self.lbl_lista.pack(pady=20)

        self.tabela_falsa = ctk.CTkTextbox(self.frame_lista, activate_scrollbars=True)
        self.tabela_falsa.pack(expand=True, fill="both", padx=20, pady=(0, 20))
        self.tabela_falsa.insert("0.0", "O sistema adapta todas as cores automaticamente!")

    # --- FUNÇÃO PARA ALTERAR O TEMA ---
    def toggle_tema(self):
        if self.tema_var.get() == "on":
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("light")

if __name__ == "__main__":
    # Começa no modo Dark por padrão
    ctk.set_appearance_mode("dark")
    app = StarSystemApp()
    app.mainloop()