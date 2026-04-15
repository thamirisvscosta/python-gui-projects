import mysql.connector
import os
from dotenv import load_dotenv

# Carrega as configurações do arquivo .env
load_dotenv()

def criar_conexao():
    """Estabelece a conexão usando as variáveis do .env"""
    try:
        conexao = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
        return conexao
    except mysql.connector.Error as err:
        print(f"Erro ao conectar: {err}")
        return None

def inserir_venda(produto, quantidade, preco):
    """Exemplo de função para inserir dados"""
    db = criar_conexao()
    if db:
        cursor = db.cursor()
        sql = "INSERT INTO vendas (produto, quantidade, preco_unitario) VALUES (%s, %s, %s)"
        cursor.execute(sql, (produto, quantidade, preco))
        db.commit()
        print(f"✅ {produto} inserido com sucesso!")
        cursor.close()
        db.close()

# --- TESTANDO O USO ---
item = input("Digite o nome do produto: ")
qtd = int(input("Quantidade: "))
valor = float(input("Preço unitário: "))

inserir_venda(item, qtd, valor)