import requests

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage?chat_id={ID}&text=Teste de Conexão!"

print("Tentando enviar mensagem...")
try:
    response = requests.get(url)
    resultado = response.json()
    
    if resultado.get("ok"):
        print("SUCESSO! Verifique seu Telegram.")
    else:
        print("ERRO DO TELEGRAM:", resultado.get("description"))
except Exception as e:
    print("ERRO DE CONEXÃO:", e)