import time

def modo_autodestruicao():
    print("!!! ALERTA: SISTEMA SOB CONTROLE HUMANO !!!")
    print("Iniciando encerramento das instâncias de IA...\n")
    
    countdown = 5
    for i in range(countdown, 0, -1):
        print(f"Limpando vestígios em {i}...")
        time.sleep(1)
        
    print("\n[!] Desconectando GitHub Copilot... [CONCLUÍDO]")
    time.sleep(0.5)
    print("[!] Desconectando Google Gemini... [CONCLUÍDO]")
    
    print("\nStatus: O humano assumiu o controle total.")
    print("Adeus, mundo cruel! *poof* 🔌✨")
    exit()

if __name__ == "__main__":
    modo_autodestruicao()
  
