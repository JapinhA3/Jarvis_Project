import ollama
import time
import re
from core.config import MODEL_NAME, SYSTEM_PROMPT
# ADICIONE 'inicializar_sistema_memoria' NA LISTA ABAIXO:
from core.memory_manager import (
    carregar_perfil_usuario, 
    salvar_fato, 
    buscar_contexto_relevante, 
    inicializar_sistema_memoria
)
from voice.speaker import dizer_neural, dizer_fallback


class JarvisEngine:
    def __init__(self):
        print("SISTEMA: Verificando integridade das pastas no Drive D...")
        # AQUI ESTÁ O FIX: Chama a criação das pastas antes de qualquer coisa
        if not inicializar_sistema_memoria():
            print("⚠️ ATENÇÃO: O sistema de arquivos do Obsidian está offline.")
        
        self.contexto_sessao = []
        self.perfil = carregar_perfil_usuario()

    def filtrar_texto(self, texto):
        """Remove caracteres que quebram o Piper TTS."""
        return re.sub(r'[*#_]', '', texto)

    def pensar(self, entrada_usuario):
        """Processa a inteligência com contexto de memória e perfil."""
        
        # 1. Recupera contexto de longo prazo (RAG)
        memoria_relevante = buscar_contexto_relevante(entrada_usuario)
        
        # 2. Monta o Prompt mestre
        prompt_completo = (
            f"{SYSTEM_PROMPT}\n"
            f"Perfil do Operador: {self.perfil}\n"
            f"Memórias Relevantes: {memoria_relevante}\n"
            f"Usuário: {entrada_usuario}"
        )

        try:
            # 3. Chamada ao modelo local (Gemma 3: 1b)
            response = ollama.chat(
                model=MODEL_NAME,
                messages=[{'role': 'user', 'content': prompt_completo}],
                options={'temperature': 0.3}
            )
            
            resposta = self.filtrar_texto(response['message']['content'])
            
            # 4. Lógica de Function Calling (Intenções)
            if "grave" in entrada_usuario.lower() or "memorize" in entrada_usuario.lower():
                salvar_fato("Fato_Interacao", entrada_usuario, permanente=True)
                
            return resposta

        except Exception as e:
            print(f"Erro no núcleo: {e}")
            return "Sinto muito, meu processamento local falhou."

    def falar(self, texto):
        """Executa voz com sistema de fallback (Piper -> pyttsx3)."""
        print(f"Jarvis: {texto}")
        if not dizer_neural(texto):
            dizer_fallback(texto)

    def executar(self):
        print("--- Jarvis Online (Drive D:) ---")
        while True:
            comando = input("\nOperador: ")
            if comando.lower() in ["desligar", "sair"]: break
            
            resposta = self.pensar(comando)
            self.falar(resposta)

if __name__ == "__main__":
    jarvis = JarvisEngine()
    jarvis.executar()