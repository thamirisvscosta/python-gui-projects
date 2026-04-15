import customtkinter as ctk
import pandas as pd
from tkinter import filedialog, messagebox
import requests # pip install requests

class PipelineApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Star Pipeline - Data Management")
        self.state('zoomed')

        # Criando abas para organizar o sistema
        self.tabview = ctk.CTkTabview(self, corner_radius=15)
        self.tabview.pack(padx=20, pady=20, fill="both", expand=True)

        self.tab_upload = self.tabview.add("Upload & ETL")
        self.tab_config = self.tabview.add("Configurações n8n")

        self.setup_upload_tab()
        self.setup_config_tab()

    def setup_upload_tab(self):
        # Lado Esquerdo: Botões e Status
        self.btn_file = ctk.CTkButton(self.tab_upload, text="Selecionar CSV/Excel", command=self.importar_arquivo)
        self.btn_file.pack(pady=20)

        self.lbl_status = ctk.CTkLabel(self.tab_upload, text="Nenhum arquivo carregado", font=("Arial", 14))
        self.lbl_status.pack(pady=10)

        # Barra de Progresso
        self.progress = ctk.CTkProgressBar(self.tab_upload, width=400)
        self.progress.set(0)
        self.progress.pack(pady=20)

        # Visualização dos dados
        self.data_preview = ctk.CTkTextbox(self.tab_upload, width=800, height=300,font=("Courier New", 13))
        self.data_preview.pack(padx=20, pady=20, fill="both", expand=True)

    def setup_config_tab(self):
        self.lbl_n8n = ctk.CTkLabel(self.tab_config, text="Webhook URL do n8n:", font=("Arial", 16))
        self.lbl_n8n.pack(pady=(20,5))
        
        self.entry_webhook = ctk.CTkEntry(self.tab_config, placeholder_text="https://n8n.seu-servidor.com/webhook/...", width=500)
        self.entry_webhook.pack(pady=10)

        self.btn_test = ctk.CTkButton(self.tab_config, text="Testar Conexão", fg_color="purple")
        self.btn_test.pack(pady=20)

    def importar_arquivo(self):
        caminho = filedialog.askopenfilename(filetypes=[("Arquivos de Dados", "*.csv *.xlsx")])
        if caminho:
            try:
                # Engenharia de Dados básica com Pandas
                df = pd.read_csv(caminho) if caminho.endswith('.csv') else pd.read_excel(caminho)
                
                # Mostra as primeiras linhas no sistema
                self.data_preview.delete("0.0", "end")
                self.data_preview.insert("0.0", df.head(10).to_string())
                
                self.lbl_status.configure(text=f"Arquivo: {caminho.split('/')[-1]} carregado com sucesso!", text_color="green")
                self.progress.set(1)
                
            except Exception as e:
                messagebox.showerror("Erro", f"Falha ao ler arquivo: {e}")

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    app = PipelineApp()
    app.mainloop()