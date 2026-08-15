import pyttsx3
import time

def dizer(texto):
    # Inicializa o motor dentro da função para garantir que ele pegue o hardware livre
    engine = pyttsx3.init()
    engine.setProperty('rate', 180)
    
    print(f"Jarvis está pronto para falar...")
    time.sleep(0.5) # Decisão de operador: pequena pausa para o hardware respirar
    
    try:
        engine.say(texto)
        engine.runAndWait()
        # Decisão técnica: finaliza o motor para liberar o driver de som
        engine.stop() 
    except Exception as e:
        print(f"Erro no driver de som: {e}")