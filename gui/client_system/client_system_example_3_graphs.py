import customtkinter as ctk
import random
import time
import threading

# Bibliotecas para Gráficos e Dados Fictícios
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class StarSystemDashboard(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 1. Configuração da Janela (Windows 10)
        self.title("Star System - Logistics Performance Dashboard (Mock)")
        self.state('zoomed') # Abre maximizado
        self.minsize(1200, 700)

        # 2. Configuração do Grid Principal (O esqueleto)
        self.grid_columnconfigure(0, weight=1) # Coluna de KPIs
        self.grid_columnconfigure(1, weight=3) # Coluna do Gráfico
        self.grid_rowconfigure(0, weight=1)

        # --- VARIÁVEIS DE DADOS FICCIONAIS ---
        self.entregas_no_prazo_var = ctk.StringVar(value="0%")
        self.volume_vendas_var = ctk.StringVar(value="R$ 0,00")
        self.pedidos_atrasados_var = ctk.StringVar(value="0")


        # --- COLUNA ESQUERDA: CARDS DE KPI ---
        self.frame_kpis = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_kpis.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        # Título da Coluna
        self.lbl_titulo_kpi = ctk.CTkLabel(self.frame_kpis, text="Visão Geral (Hoje)", font=("Arial", 22, "bold"))
        self.lbl_titulo_kpi.pack(pady=(20, 30), padx=20)

        # -- CARD 1: ENTREGAS NO PRAZO --
        self.card_prazo = self.criar_card_kpi(self.frame_kpis, "Entregas no Prazo", self.entregas_no_prazo_var, "#00A36C") # Verde
        self.card_prazo.pack(pady=10, fill="x", padx=10)

        # -- CARD 2: VOLUME DE VENDAS --
        self.card_vendas = self.criar_card_kpi(self.frame_kpis, "Volume de Vendas (Mock)", self.volume_vendas_var, "#1F77B4") # Azul
        self.card_vendas.pack(pady=10, fill="x", padx=10)

        # -- CARD 3: PEDIDOS ATRASADOS --
        self.card_atrasados = self.criar_card_kpi(self.frame_kpis, "Pedidos em Atraso", self.pedidos_atrasados_var, "#D32F2F") # Vermelho
        self.card_atrasados.pack(pady=10, fill="x", padx=10)

        # Botão para "Simular Novas Métricas"
        self.btn_simular = ctk.CTkButton(self.frame_kpis, text="Recalcular Métricas", command=self.simular_metricas, fg_color="#6200ea")
        self.btn_simular.pack(pady=30)


        # --- COLUNA DIREITA: AREA DO GRAFICO ---
        self.frame_grafico = ctk.CTkFrame(self, corner_radius=15)
        self.frame_grafico.grid(row=0, column=1, padx=(10, 20), pady=20, sticky="nsew")

        # Título do Gráfico
        self.lbl_titulo_graf = ctk.CTkLabel(self.frame_grafico, text="Tendência de Entregas Semanais (Mock)", font=("Arial", 18))
        self.lbl_titulo_graf.pack(pady=10)

        # --- AREA PARA O PLOT DO MATPLOTLIB ---
        # Criamos o container transparente para o gráfico
        self.canvas_container = ctk.CTkFrame(self.frame_grafico, fg_color="transparent")
        self.canvas_container.pack(expand=True, fill="both", padx=10, pady=(0, 10))

        # Inicializa as variáveis do gráfico
        self.figure = None
        self.ax = None
        self.canvas = None

        # Roda a simulação inicial (calcula dados e plota gráfico)
        self.simular_metricas()


    # --- FUNÇÃO AUXILIAR: CRIA UM CARD DE KPI ---
    def criar_card_kpi(self, parent, titulo, variavel_texto, cor_destaque):
        card = ctk.CTkFrame(parent, corner_radius=10)
        lbl_titulo = ctk.CTkLabel(card, text=titulo, font=("Arial", 12))
        lbl_titulo.pack(pady=(10, 5))
        
        lbl_valor = ctk.CTkLabel(card, textvariable=variavel_texto, font=("Arial", 28, "bold"), text_color=cor_destaque)
        lbl_valor.pack(pady=(0, 10))
        return card


    # --- FUNÇÃO PRINCIPAL: SIMULAÇÃO DE DADOS E PLOTAGEM ---
    def simular_metricas(self):
        # 1. Gera dados fictícios (Mock Data)
        porcentagem = random.uniform(85.0, 99.5)
        self.entregas_no_prazo_var.set(f"{porcentagem:.1f}%")
        
        volume = random.uniform(50000.00, 250000.00)
        self.volume_vendas_var.set(f"R$ {volume:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
        
        atrasados = random.randint(3, 25)
        self.pedidos_atrasados_var.set(str(atrasados))

        # 2. GERA DADOS PARA O GRAFICO
        dias = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sab", "Dom"]
        vendas = [random.randint(100, 150) for _ in range(7)]

        # 3. PLOTA O GRAFICO USANDO MATPLOTLIB
        self.plotar_tendencia_semanal(dias, vendas)


    # --- FUNÇÃO DE PLOTAGEM DO GRAFICO ---
    def plotar_tendencia_semanal(self, dias, vendas):
        # Limpa o canvas anterior se houver
        if self.canvas:
            self.canvas.get_tk_widget().destroy()

        # Cria a figura do Matplotlib (com fundo transparente)
        # O CustomTkinter "Dark" usa fundo cinza, o plot se adapta
        plt.style.use('dark_background')
        self.figure, self.ax = plt.subplots(figsize=(8, 4), dpi=100)
        self.figure.patch.set_facecolor('#2b2b2b') # Cor do frame do CustomTkinter
        self.ax.set_facecolor('#2b2b2b')

        # Plota a linha (com cor CustomTkinter "blue")
        self.ax.plot(dias, vendas, marker='o', linestyle='-', color='#1F77B4', linewidth=2.5)

        # Configurações do Gráfico
        self.ax.set_title("Volume de Pedidos", fontsize=12)
        self.ax.set_xlabel("Dias da Semana", fontsize=10)
        self.ax.set_ylabel("Quantidade de Pedidos", fontsize=10)
        self.ax.grid(True, linestyle='--', alpha=0.5)

        # Integração do Matplotlib com o Tkinter
        self.canvas = FigureCanvasTkAgg(self.figure, master=self.canvas_container)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(expand=True, fill="both")


if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    app = StarSystemDashboard()
    app.mainloop()