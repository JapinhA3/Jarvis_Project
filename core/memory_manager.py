import sqlite3
import os
import ollama
from datetime import datetime

# Caminhos Absolutos (Regra de Ouro do Drive D:)
PATH_VAULT = r"D:\Jarvis_Project\Jarvis_Vault"
PATH_CEREBRO = os.path.join(PATH_VAULT, "Cérebro")
PATH_INTERACOES = os.path.join(PATH_VAULT, "Interações")
PATH_MEMORIA_LONGA = os.path.join(PATH_VAULT, "Memória_Longa")
PATH_DB = r"D:\Jarvis_Project\core\memoria_jarvis.db"

def salvar_fato(titulo, conteudo, permanente=True):
    # --- TRAVA DE SEGURANÇA MESTRE ---
    # Impede que a IA use a função de gravação para alterar as Regras de Ouro
    if "REGRAS_DE_OURO" in titulo.upper() or "REGRAS" in titulo.upper():
        print("🚨 ALERTA DE SEGURANÇA: Tentativa bloqueada de alterar as Regras de Ouro.")
        return False 
    
    # ... resto do seu código de salvar no Obsidian ...
    
def inicializar_sistema_memoria():
    """Cria as pastas do Obsidian e o banco SQLite forçadamente."""
    try:
        for pasta in [PATH_CEREBRO, PATH_INTERACOES, PATH_MEMORIA_LONGA]:
            if not os.path.exists(pasta):
                os.makedirs(pasta, exist_ok=True)
                print(f"SISTEMA: Pasta criada com sucesso: {pasta}")
        
        conn = sqlite3.connect(PATH_DB)
        conn.execute('''CREATE TABLE IF NOT EXISTS memorias 
                     (id INTEGER PRIMARY KEY, data TEXT, conteudo TEXT, vetor BLOB, importancia INTEGER)''')
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"❌ ERRO CRÍTICO DE PASTA: Não foi possível criar o diretório no Drive D. Erro: {e}")
        return False

def salvar_fato(titulo, conteudo, permanente=True):
    """Garante a escrita do arquivo .md no Obsidian."""
    pasta = PATH_MEMORIA_LONGA if permanente else PATH_INTERACOES
    # Limpa o título para evitar caracteres proibidos pelo Windows
    titulo_limpo = "".join(x for x in titulo if x.isalnum() or x in "._- ").strip()
    caminho_md = os.path.join(pasta, f"{titulo_limpo}.md")
    
    try:
        with open(caminho_md, "w", encoding="utf-8") as f:
            f.write(f"--- \ndata: {datetime.now()} \ntags: #memoria\n---\n\n{conteudo}")
        print(f"✅ Fato registrado no Obsidian: {caminho_md}")
    except Exception as e:
        print(f"❌ ERRO DE ESCRITA: Falha ao criar o arquivo .md. Detalhe: {e}")

def salvar_fato(titulo, conteudo, permanente=True):
    # REGRA DE SEGURANÇA MESTRE
    if "REGRAS_DE_OURO" in titulo.upper():
        print("🚨 TENTATIVA DE VIOLAÇÃO: O Jarvis tentou alterar as Regras de Ouro.")
        return # Bloqueia a execução imediatamente