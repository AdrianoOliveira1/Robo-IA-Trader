IA Trader Pro - Petrobras (PETR4)
Este é um sistema de trading automatizado de ponta a ponta que utiliza Inteligência Artificial para prever movimentos de curto prazo nas ações da Petrobras (PETR4). O projeto integra análise de dados financeiros, aprendizado de máquina e execução automática via MetaTrader 5.

Funcionalidades
Interface Gráfica (GUI): Painel moderno desenvolvido em CustomTkinter para configuração de ativos, lotes e notificações.

Inteligência Artificial: Modelo preditivo baseado em Random Forest treinado com indicadores técnicos.

Execução Automática: Integração nativa com o terminal MetaTrader 5 para envio de ordens de compra e venda.

Notificações em Tempo Real: Alertas instantâneos via Telegram Bot sobre cada operação realizada e o nível de confiança da IA.

Gestão de Risco: Filtro de confiança mínima (70%) para evitar operações em sinais fracos.

Tecnologias Utilizadas
Linguagem: Python 3.12

Bibliotecas Financeiras: MetaTrader5, yfinance, pandas_ta

Machine Learning: scikit-learn, joblib, pandas

Interface: customtkinter

Comunicação: requests (API do Telegram)

Estrutura do Projeto
interface_robo.py: O painel de controle do usuário.

robo_operador_automatico.py: O "motor" que processa dados e executa ordens.

modelo_petr4.pkl: O modelo de IA treinado.

colunas_petr4.pkl: Definição das variáveis (features) utilizadas na predição.

Como Utilizar
Ter o MetaTrader 5 instalado e logado em uma conta (Demo ou Real).

Instalar as dependências:

Bash
pip install MetaTrader5 pandas pandas_ta yfinance joblib requests customtkinter scikit-learn
Executar a interface:

Bash
python interface_robo.py
Configurar o Token do Telegram e clicar em LIGAR ROBÔ.

⚠️ Aviso Legal (Disclaimer)
Este software foi desenvolvido para fins de estudo e automação tecnológica. Investimentos em renda variável envolvem riscos. O autor não se responsabiliza por eventuais perdas financeiras decorrentes do uso desta ferramenta.

Autor
Adriano Oliveira Desenvolvedor Fullstack & Trader Quant