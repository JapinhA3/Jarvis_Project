import ollama
from duckduckgo_search import DDGS
from core.config import MODEL_NAME, SYSTEM_PROMPT

def pesquisar_web(termo):
    """Realiza uma busca rápida e retorna os principais resultados."""
    print(f"SISTEMA: Pesquisando na web por: {termo}...")
    resultados = []
    with DDGS() as ddgs:
        for r in ddgs.text(termo, max_results=3):
            resultados.append(f"Título: {r['title']}\nConteúdo: {r['body']}")
    return "\n\n".join(resultados)

def processar_com_internet(pergunta):
    # 1. Decide se precisa de internet (Lógica simples de Operador)
    if any(palavra in pergunta.lower() for palavra in ["quem é", "notícia", "pesquise", "hoje"]):
        contexto_web = pesquisar_web(pergunta)
        prompt_final = f"Contexto da Internet:\n{contexto_web}\n\nPergunta do Operador: {pergunta}"
    else:
        prompt_final = pergunta

    # 2. Processa localmente no Ollama
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {'role': 'system', 'content': SYSTEM_PROMPT},
            {'role': 'user', 'content': prompt_final}
        ]
    )
    return response['message']['content']