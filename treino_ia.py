import pandas as pd
import pandas_ta as ta
import yfinance as yf
import joblib  # <--- Faltava isso aqui no topo!
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

print("Restaurando Equilíbrio Estatístico...")

# 1. Download dos dados
df = yf.download("PETR4.SA", period="5y", interval="1d")
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)

if not df.empty:
    df = df.copy()
    
    # 2. Indicadores
    df['RSI'] = ta.rsi(df['Close'], length=14)
    bbands = ta.bbands(df['Close'], length=20, std=2)
    df['BBP'] = bbands.filter(like='BBP').iloc[:, 0]

    # 3. Alvo (2 dias para frente)
    df['Alvo'] = (df['Close'].shift(-2) > df['Close']).astype(int)
    df.dropna(inplace=True)
    
    # 4. Preparação
    colunas_ia = ['RSI', 'BBP']
    X = df[colunas_ia]
    y = df['Alvo']
    
    X_treino, X_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.2, random_state=42)

    # 5. Treinamento
    modelo = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
    modelo.fit(X_treino, y_treino)

    # 6. Resultados
    acuracia = accuracy_score(y_teste, modelo.predict(X_teste))

    print("\n" + "="*30)
    print(f"ESTRATÉGIA EQUILIBRADA")
    print(f"Acurácia: {acuracia * 100:.2f}%")
    print("="*30)

    ultima_entrada = df[colunas_ia].tail(1)
    prob = modelo.predict_proba(ultima_entrada)
    
    # 7. Verificação de sinal
    if prob[0][1] > 0.55:
        print(f"SINAL: COMPRA 📈 (Confiança: {prob[0][1]*100:.2f}%)")
    elif prob[0][0] > 0.55:
        print(f"SINAL: VENDA 📉 (Confiança: {prob[0][0]*100:.2f}%)")
    else:
        print("SINAL: NEUTRO ⚪ (IA prefere não arriscar)")

    # 8. SALVANDO O MODELO (O que deu erro antes)
    joblib.dump(modelo, 'modelo_petr4.pkl')
    joblib.dump(colunas_ia, 'colunas_petr4.pkl')
    print("\nCérebro do robô salvo com sucesso! (modelo_petr4.pkl)")