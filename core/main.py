import ollama
import sys
import os
import re
from datetime import datetime
from config import (MODEL_NAME, SYSTEM_PROMPT, CLEAN_REGEX, VAULT_PATH, 
                    INTERACOES_PATH, MEMORIA_LONGA_PATH, MEMORIA_MESTRA)

# Integração com o Drive D: (Caminho absoluto para evitar erros)
sys.path.append(r'D:\Jarvis_Project')
from voice.speaker import dizer 

def carregar_memorias():
    """Lê os arquivos de memória longa para dar consciência à IA local."""
    memorias_encontradas = ""
    if os.path.exists(MEMORIA_LONGA_PATH):
        arquivos = [f for f in os.listdir(MEMORIA_LONGA_PATH) if f.endswith('.md')]
        for arquivo in arquivos:
            caminho = os.path.join(MEMORIA_LONGA_PATH, arquivo)
            with open(caminho, "r", encoding="utf-8") as f:
                conteudo = f.read()
                # Precisão Técnica: O cabeçalho deve ser idêntico ao do salvamento
                if "## Fato Memorizado:" in conteudo:
                    fato = conteudo.split("## Fato Memorizado:")[-1].strip()
                    memorias_encontradas += f"- {fato}\n"
    return memorias_encontradas

def salvar_no_obsidian(pergunta, resposta):
    """Registra a conversa diária e cria links para o gráfico do Obsidian [6]."""
    data_hoje = datetime.now().strftime("%Y-%m-%d")
    hora = datetime.now().strftime("%H:%M:%S")
    caminho = os.path.join(INTERACOES_PATH, f"Log_{data_hoje}.md")
    
    os.makedirs(INTERACOES_PATH, exist_ok=True)
    novo = not os.path.exists(caminho)
    
    with open(caminho, "a", encoding="utf-8") as f:
        if novo:
            f.write(f"# 📅 Logs de {data_hoje}\nConexão: [[{MEMORIA_MESTRA}]]\n\n")
        f.write(f"### 🕒 {hora}\n**Usuário:** {pergunta}\n**Jarvis:** {resposta}\n---\n\n")

def salvar_memoria_longa(texto):
    """Cria uma nota permanente que será lida em conversas futuras [4]."""
    os.makedirs(MEMORIA_LONGA_PATH, exist_ok=True)
    data_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    caminho = os.path.join(MEMORIA_LONGA_PATH, f"Fato_{data_id}.md")
    
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(f"# 🧠 Memória Longa\nRegistrado: {datetime.now()}\n")
        f.write(f"Conexão: [[{MEMORIA_MESTRA}]]\n\n")
        f.write(f"## Fato Memorizado:\n{texto}")
    return "Informação guardada na minha memória de longo prazo."

def iniciar():
    print(f"--- Jarvis Online | Autonomia Digital Ativa ---")
    dizer("Sistemas carregados. Memória e voz prontas.")

    while True:
        pergunta = input("\nVocê: ")
        if pergunta.lower() in ['sair', 'parar', 'tchau']: break

        # GATILHOS DE MEMÓRIA (Protocolo de Operador para evitar alucinações [1])
        gatilhos = ["guarde na memória", "lembre-se que", "lembre-se de que", "anote que"]
        if any(g in pergunta.lower() for g in gatilhos):
            fato = pergunta.lower()
            for g in gatilhos:
                fato = fato.replace(g, "")
            fato = fato.strip()
            aviso = salvar_memoria_longa(fato)
            print(f"Jarvis: {aviso}")
            dizer(aviso)
            continue

        try:
            # Sincronização de Contexto: Lê o que está no HD [1]
            memorias = carregar_memorias()
            
            # Injeção Agressiva: Força o modelo 1b a priorizar os fatos do HD [2]
            contexto_sistema = f"{SYSTEM_PROMPT}\n\nCONHECIMENTO SOBRE O USUÁRIO:\n{memorias}"

            # Chamada local ao Ollama [3]
            response = ollama.chat(model=MODEL_NAME, messages=[
                {'role': 'system', 'content': contexto_sistema},
                {'role': 'user', 'content': pergunta},
            ])

            resposta_ia = response['message']['content']
            resposta_limpa = re.sub(CLEAN_REGEX, '', resposta_ia)
            
            print(f"Jarvis: {resposta_limpa}")
            salvar_no_obsidian(pergunta, resposta_limpa)
            dizer(resposta_limpa) # Fala offline via pyttsx3 [5]

        except Exception as e:
            print(f"Erro de Operação: {e}")

if __name__ == "__main__":
    iniciar()