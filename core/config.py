import os

# CONFIGURAÇÕES DE HARDWARE E IA
MODEL_NAME = 'gemma3:1b'  # Modelo leve para garantir performance local [1]

# INSTRUÇÃO DE SISTEMA (PROMPT)
# Define a personalidade: curta, objetiva e sem caracteres especiais
SYSTEM_PROMPT = (
    "Você é o Jarvis. Responda de forma extremamente curta e objetiva. "
    "Nunca use caracteres especiais como asteriscos, hashtags ou markdown. "
    "Responda apenas com texto puro e simples para facilitar a síntese de voz."
    "Você é o Jarvis. Responda de forma curta e objetiva. Se não tiver certeza sobre um fato, não invente informações e admita que não sabe."
)

# FILTRO DE LIMPEZA
# Remove qualquer símbolo que a IA possa gerar para não confundir a voz robótica
CLEAN_REGEX = r'[^\w\s.,!/?áéíóúâêîôûãõç]'

# CONFIGURAÇÃO DA MEMÓRIA (OBSIDIAN)
VAULT_PATH = r"D:\Jarvis_Project\Jarvis_Vault"
INTERACOES_PATH = os.path.join(VAULT_PATH, "Interações")
MEMORIA_MESTRA = "Memória Global" # Nome do nó central no gráfico [5]


# ESTRUTURA DE MEMÓRIA (Obsidian no Drive D:) [4]
VAULT_PATH = r"D:\Jarvis_Project\Jarvis_Vault"
INTERACOES_PATH = os.path.join(VAULT_PATH, "Interações")
MEMORIA_LONGA_PATH = os.path.join(VAULT_PATH, "Memória_Longa")
MEMORIA_MESTRA = "Memória Global" # Conexão central para o Modo de Gráfico [6]