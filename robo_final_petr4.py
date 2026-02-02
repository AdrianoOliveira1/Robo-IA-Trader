import MetaTrader5 as mt5
import pandas as pd
import pandas_ta as ta
import yfinance as yf
import joblib
import time

# 1. CONFIGURAÇÕES INICIAIS
SIMBOLO = "PETR4" # No MT5 de conta demo, às vezes é apenas PETR4 (sem .SA)
QUANTIDADE = 100  # Quantidade de ações para comprar/vender

# 2. CARREGAR IA
modelo = joblib.load('modelo_petr4.pkl')
colunas_ia = joblib.load('colunas_petr4.pkl')

def enviar_ordem(tipo_ordem):
    """ Função que realmente clica no botão do MetaTrader """
    mt5.initialize()
    # Prepara a estrutura da ordem
    ordem = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": SIMBOLO,
        "volume": float(QUANTIDADE),
        "type": tipo_ordem,
        "magic": 123456,
        "comment": "Robo IA Adriano",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_RETURN,
    }
    # Envia para a corretora
    resultado = mt5.order_send(ordem)
    return resultado

# 3. ANALISAR E EXECUTAR
print(f"--- INICIANDO MONITORAMENTO {SIMBOLO} ---")

# Busca dados para a IA
df = yf.download("PETR4.SA", period="60d", interval="1d", progress=False)
if isinstance(df.columns, pd.MultiIndex): df.columns = df.columns.get_level_values(0)

# Calcula Indicadores
df = df.copy()
df['RSI'] = ta.rsi(df['Close'], length=14)
bbands = ta.bbands(df['Close'], length=20, std=2)
df['BBP'] = bbands.filter(like='BBP').iloc[:, 0]
df.dropna(inplace=True)

# Previsão da IA
ultima_linha = df[colunas_ia].tail(1)
prob = modelo.predict_proba(ultima_linha)
chance_queda, chance_alta = prob[0][0] * 100, prob[0][1] * 100

print(f"Análise concluída. Alta: {chance_alta:.2f}% | Baixa: {chance_queda:.2f}%")

# 4. LÓGICA DE EXECUÇÃO (Só opera com confiança acima de 70%)
if chance_alta > 70:
    print("🚀 CONFIANÇA ALTA EM ALTA! Enviando ordem de COMPRA...")
    res = enviar_ordem(mt5.ORDER_TYPE_BUY)
    print("Ordem enviada!" if res.retcode == mt5.TRADE_RETCODE_DONE else f"Erro: {res.comment}")

elif chance_queda > 70:
    print("📉 CONFIANÇA ALTA EM QUEDA! Enviando ordem de VENDA...")
    res = enviar_ordem(mt5.ORDER_TYPE_SELL)
    print("Ordem enviada!" if res.retcode == mt5.TRADE_RETCODE_DONE else f"Erro: {res.comment}")

else:
    print("Neutralidade. Nenhuma ordem enviada por falta de confiança estatística.")

mt5.shutdown()