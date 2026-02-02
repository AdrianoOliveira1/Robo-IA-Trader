import MetaTrader5 as mt5

# 1. Tentar conectar ao MetaTrader 5
if not mt5.initialize():
    print("Falha ao iniciar MetaTrader5. Verifique se o terminal está aberto.")
    quit()

# 2. Pegar informações da sua conta
conta_info = mt5.account_info()

if conta_info is not None:
    print("="*40)
    print("CONEXÃO ESTABELECIDA COM SUCESSO!")
    print(f"Corretora: {conta_info.company}")
    print(f"Número da Conta: {conta_info.login}")
    print(f"Saldo Atual: R$ {conta_info.balance:.2f}")
    print("="*40)
else:
    print("Não foi possível obter as informações da conta.")

# Encerra a conexão
mt5.shutdown()