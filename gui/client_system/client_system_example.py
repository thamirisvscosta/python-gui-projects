import customtkinter as ctk

class StarSystemApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 1. Configuração da Janela (Windows 10)
        self.title("Star System - Cadastro de Clientes")
        self.state('zoomed') # Abre em tela cheia
        self.minsize(1000, 600)

        # 2. Configuração do Grid Principal (O esqueleto da tela)
        # Coluna 0 (Cadastro) terá menos peso que a Coluna 1 (Tabela/Busca)
        self.grid_columnconfigure(0, weight=1) 
        self.grid_columnconfigure(1, weight=3) 
        self.grid_rowconfigure(0, weight=1)

        # --- QUADRADO 1: AREA DE CADASTRO (Lado Esquerdo) ---
        self.frame_cadastro = ctk.CTkFrame(self, corner_radius=15)
        # padx=(20, 10) cria margem maior na esquerda e menor entre os frames
        self.frame_cadastro.grid(row=0, column=0, padx=(20, 10), pady=20, sticky="nsew")

        # Título dentro do quadrado de cadastro
        self.lbl_titulo = ctk.CTkLabel(self.frame_cadastro, text="Novo Cadastro", font=("Arial", 20, "bold"))
        self.lbl_titulo.pack(pady=20, padx=20)

        # Campos de entrada (Inputs)
        self.entry_nome = ctk.CTkEntry(self.frame_cadastro, placeholder_text="Nome do Cliente", width=250)
        self.entry_nome.pack(pady=10)

        self.entry_email = ctk.CTkEntry(self.frame_cadastro, placeholder_text="E-mail", width=250)
        self.entry_email.pack(pady=10)

        self.btn_salvar = ctk.CTkButton(self.frame_cadastro, text="Salvar Cliente", fg_color="green", hover_color="#006400")
        self.btn_salvar.pack(pady=30)


        # --- QUADRADO 2: AREA DE LISTAGEM (Lado Direito) ---
        self.frame_lista = ctk.CTkFrame(self, corner_radius=15, fg_color="#850303") # Cor levemente diferente
        # padx=(10, 20) completa o espaçamento entre eles
        self.frame_lista.grid(row=0, column=1, padx=(10, 20), pady=20, sticky="nsew")

        # Barra de Busca dentro do frame da direita
        self.frame_busca = ctk.CTkFrame(self.frame_lista, fg_color="#fff000")
        self.frame_busca.pack(fill="x", padx=20, pady=20)

        self.entry_busca = ctk.CTkEntry(self.frame_busca, placeholder_text="Pesquisar por nome...", width=400)
        self.entry_busca.pack(side="left", padx=10)

        self.btn_busca = ctk.CTkButton(self.frame_busca, text="Buscar", width=100)
        self.btn_busca.pack(side="left")

        # Simulação de uma área de dados (ex: onde ficaria a tabela)
        self.tabela_falsa = ctk.CTkTextbox(self.frame_lista, activate_scrollbars=True)
        self.tabela_falsa.pack(expand=True, fill="both", padx=20, pady=(0, 20))
        self.tabela_falsa.insert("0.0", "ID | NOME | EMAIL\n" + "-"*50 + "\n1 | Thamiris Costa | thamiris@email.com")

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    app = StarSystemApp()
    app.mainloop()