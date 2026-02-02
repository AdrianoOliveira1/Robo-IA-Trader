import pandas as pd
import pandas_ta as ta
import yfinance as yf

print("--- Verificando Instalação ---")
print(f"Pandas ok! Versão: {pd.__version__}")

# Teste rápido: baixando 1 dia de dados da Petrobras
print("Tentando buscar dados do mercado...")
dados = yf.download("PETR4.SA", period="1d", interval="1m")

if not dados.empty:
    print("Sucesso! O robô já consegue ler o mercado.")
    # Teste de indicador
    dados['RSI'] = ta.rsi(dados['Close'], length=14)
    print("Cálculo de indicadores: Funcionando!")
else:
    print("Erro: Não foi possível buscar os dados. Verifique sua internet.")