import pandas as pd
import pandas_ta as ta
import yfinance as yf

# 1. Pegar dados históricos (precisamos de bastante dado para a IA aprender)
print("Baixando dados para treinamento...")
df = yf.download("PETR4.SA", period="60d", interval="5m") 

# 2. Criar os indicadores (os 'olhos' da IA)
df['RSI'] = ta.rsi(df['Close'], length=14)
df['EMA_20'] = ta.ema(df['Close'], length=20)
df['ATR'] = ta.atr(df['High'], df['Low'], df['Close'], length=14) # Mede a volatilidade

# 3. Criar o nosso ALVO (O que queremos prever?)
# Vamos tentar prever se o preço vai estar MAIOR daqui a 3 períodos (15 minutos)
df['Alvo'] = (df['Close'].shift(-3) > df['Close']).astype(int)

# 4. Limpar os dados (remover as linhas onde os indicadores ainda não calcularam)
df.dropna(inplace=True)

print("Dados preparados com sucesso!")
print(df[['Close', 'RSI', 'Alvo']].tail())