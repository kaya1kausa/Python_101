def executar_ataque(senha_para_testar):
    print("Iniciando ataque de força bruta...")
    for tentativa in range(0, 10000):
        chute = f"{tentativa:04d}"
        print(f"Tentando: {chute}...", end="\r")
        
        if chute == senha_para_testar:
            print(f"\nSenha quebrada com sucesso: {chute}") # Sem a barra invertida!
            break

# --- LINHA DE COMANDO PRINCIPAL (Parede Esquerda) ---
print("--- SISTEMA DE SEGURANÇA FINTECH ---")
senha_alvo = input("Cadastre uma senha de 4 digitos: ")
executar_ataque(senha_alvo)