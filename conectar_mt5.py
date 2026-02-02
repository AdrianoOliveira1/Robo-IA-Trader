import MetaTrader5 as mt5

# Tenta iniciar a conexão
if not mt5.initialize():
    print("ERRO: Não foi possível conectar ao MetaTrader 5. Verifique se ele está aberto!")
else:
    print("="*40)
    print("CONEXÃO COM MT5 BEM-SUCEDIDA!")
    
    conta = mt5.account_info()
    if conta is not None:
        print(f"Corretora: {conta.company}")
        print(f"Conta:     {conta.login}")
        print(f"Saldo:     R$ {conta.balance:.2f}")
    
    print("="*40)
    mt5.shutdown()