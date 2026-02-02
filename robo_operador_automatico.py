import MetaTrader5 as mt5
import pandas as pd
import pandas_ta as ta
import yfinance as yf
import joblib
import time
import requests
import json
from datetime import datetime

# =========================================================
# 1. CARREGAR CONFIGURAÇÕES DINÂMICAS (DA INTERFACE)
# =========================================================
def carregar_config():
    try:
        with open('config.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("Erro: Arquivo config.json não encontrado. Use a interface primeiro.")
        return None

config = carregar_config()

if config:
    SIMBOLO = config['ativo']
    QUANTIDADE = float(config['lote'])
    TELEGRAM_TOKEN = config['token']
    TELEGRAM_CHAT_ID = config['chat_id']
else:
    # Fallback caso a interface não tenha sido usada
    SIMBOLO = "PETR4"
    QUANTIDADE = 100.0
    TELEGRAM_TOKEN = ""
    TELEGRAM_CHAT_ID = ""

CONFIANCA_MINIMA = 70.0
INTERVALO_CHECK = 3600 # 1 hora

# =========================================================
# 2. FUNÇÕES DE COMUNICAÇÃO E EXECUÇÃO
# =========================================================
def enviar_telegram(mensagem):
    if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
        return
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage?chat_id={TELEGRAM_CHAT_ID}&text={mensagem}"
    try:
        requests.get(url)
    except:
        print("Erro ao conectar com o Telegram.")

def enviar_ordem(tipo_ordem):
    if not mt5.initialize(): 
        print("Erro ao iniciar MT5")
        return None
    
    # Verifica se o símbolo existe no MT5
    symbol_info = mt5.symbol_info(SIMBOLO)
    if symbol_info is None:
        print(f"Símbolo {SIMBOLO} não encontrado no MT5.")
        return None

    # Prepara a estrutura da ordem
    price = mt5.symbol_info_tick(SIMBOLO).ask if tipo_ordem == mt5.ORDER_TYPE_BUY else mt5.symbol_info_tick(SIMBOLO).bid
    
    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": SIMBOLO,
        "volume": QUANTIDADE,
        "type": tipo_ordem,
        "price": price,
        "magic": 123456,
        "comment": "IA Trader Pro - Execução",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_RETURN,
    }
    
    resultado = mt5.order_send(request)
    return resultado

# =========================================================
# 3. CARREGAR INTELIGÊNCIA ARTIFICIAL
# =========================================================
try:
    modelo = joblib.load('modelo_petr4.pkl')
    colunas_ia = joblib.load('colunas_petr4.pkl')
except:
    print("Erro: Arquivos do modelo IA não encontrados!")
    exit()

# =========================================================
# 4. LOOP PRINCIPAL DE MONITORAMENTO
# =========================================================
print(f"--- ROBÔ IA INICIADO ---")
print(f"Ativo: {SIMBOLO} | Lote: {QUANTIDADE}")
enviar_telegram(f"🤖 Robô IA para {SIMBOLO} iniciado com sucesso!")

while True:
    agora = datetime.now()
    
    # Verifica Horário de Pregão (Seg-Sex, 10h às 18h)
    if agora.weekday() < 5 and 10 <= agora.hour < 18:
        print(f"[{agora.strftime('%H:%M:%S')}] Analisando mercado...")
        
        try:
            # Lógica inteligente para o Ticker
            if SIMBOLO.upper() == "PBR":
                ticker = "PBR"  # Mercado Americano (NYSE)
            else:
                # Se não for PBR e não tiver .SA, ele adiciona (Mercado Brasileiro)
                ticker = SIMBOLO + ".SA" if ".SA" not in SIMBOLO.upper() else SIMBOLO
            
            print(f"[{agora.strftime('%H:%M:%S')}] Baixando dados de: {ticker}...")
            df = yf.download(ticker, period="60d", interval="1d", progress=False)
             #try:
            # Busca dados do Yahoo Finance
            #ticker = SIMBOLO + ".SA" if ".SA" not in SIMBOLO else SIMBOLO
            #df = yf.download(ticker, period="60d", interval="1d", progress=False)
            
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            
            df = df.copy()
            df['RSI'] = ta.rsi(df['Close'], length=14)
            bbands = ta.bbands(df['Close'], length=20, std=2)
            df['BBP'] = bbands.filter(like='BBP').iloc[:, 0]
            df.dropna(inplace=True)

            # Previsão da IA
            ultima_linha = df[colunas_ia].tail(1)
            prob = modelo.predict_proba(ultima_linha)
            chance_queda, chance_alta = prob[0][0] * 100, prob[0][1] * 100

            print(f"Probabilidades: Alta {chance_alta:.2f}% | Queda {chance_queda:.2f}%")

            # Decisão
            if chance_alta >= CONFIANCA_MINIMA:
                msg = f"🚀 COMPRA {SIMBOLO}! Confiança: {chance_alta:.2f}%"
                print(msg)
                enviar_telegram(msg)
                enviar_ordem(mt5.ORDER_TYPE_BUY)
            
            elif chance_queda >= CONFIANCA_MINIMA:
                msg = f"📉 VENDA {SIMBOLO}! Confiança: {chance_queda:.2f}%"
                print(msg)
                enviar_telegram(msg)
                enviar_ordem(mt5.ORDER_TYPE_SELL)
            
        except Exception as e:
            print(f"Erro no ciclo: {e}")
    else:
        print(f"[{agora.strftime('%H:%M:%S')}] Mercado fechado. Aguardando abertura.")

    time.sleep(INTERVALO_CHECK)