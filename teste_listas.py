#Tuple:
print ("---    FIREWALL FINTECH: MONITORAMENTO DE ACESSOS ---")
servidor_host = ("192.168.1.1",8080)
print ("Monitorando o sercidor de IP: {servidor_host{0} na porta {servidor_host[1]}")

#Dictionary
usuario_logado = {
"username": "kaya_dev",
"status": "admin",
"tentativas_invasao": 3
}

print(f"\nAlerta! O usuário '{usuario_logado['username']}' está logado como '{usuario_logado['status']}'.")
print(f"Este usuário já tentou burlar o sistema {usuario_logado['tentativas_invasao']} vezes.")

# Modificando o dicionário de forma simples:
usuario_logado["tentativas_invasao"] += 1
print(f"Nova tentativa detectada! Total de ataques: {usuario_logado['tentativas_invasao']}")