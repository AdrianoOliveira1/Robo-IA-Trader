import pandas as pd
import pandas_ta as ta
import yfinance as yf
import joblib
import os

# 1. CARREGAR O MODELO SALVO
try:
    modelo = joblib.load('modelo_petr4.pkl')
    colunas_ia = joblib.load('colunas_petr4.pkl')
except:
    print("Erro: Arquivos de memória não encontrados. Rode o treino_ia.py primeiro.")
    exit()

# 2. BUSCAR DADOS ATUAIS
# Pegamos apenas os últimos 60 dias para ser ultra rápido
df = yf.download("PETR4.SA", period="60d", interval="1d", progress=False)

# Ajuste de colunas (Achatar MultiIndex)
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)

df = df.copy()

# 3. GERAR OS INDICADORES EXATAMENTE COMO NO TREINO
df['RSI'] = ta.rsi(df['Close'], length=14)
bbands = ta.bbands(df['Close'], length=20, std=2)
df['BBP'] = bbands.filter(like='BBP').iloc[:, 0]
df.dropna(inplace=True)

# 4. EXECUTAR A PREVISÃO
ultima_linha = df[colunas_ia].tail(1)
probabilidade = modelo.predict_proba(ultima_linha)

# Separando as probabilidades
chance_queda = probabilidade[0][0] * 100
chance_alta = probabilidade[0][1] * 100

# 5. EXIBIR PAINEL DE CONTROLE
os.system('cls' if os.name == 'nt' else 'clear') # Limpa o terminal
print("="*45)
print(f"      ROBÔ OPERADOR IA - PETR4.SA")
print("="*45)
print(f"Última Atualização: {df.index[-1].strftime('%d/%m/%Y %H:%M')}")
print(f"Preço de Fechamento: R$ {df['Close'].iloc[-1]:.2f}")
print("-" * 45)

if chance_alta > 55:
    print(f"DECISÃO: COMPRA 📈")
    print(f"CONFIANÇA: {chance_alta:.2f}%")
elif chance_queda > 55:
    print(f"DECISÃO: VENDA 📉")
    print(f"CONFIANÇA: {chance_queda:.2f}%")
else:
    print("DECISÃO: NEUTRO ⚪ (Aguardar melhor sinal)")

print("="*45)