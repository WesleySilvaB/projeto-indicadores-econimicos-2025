import requests
import pandas as pd

url_selic = 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados?formato=json&dataInicial=01/01/2025&dataFinal=31/12/2025'

resposta_selic = requests.get(url_selic)

dados_selic = resposta_selic.json()

tabela_selic = pd.DataFrame(dados_selic)

tabela_selic['data'] = pd.to_datetime(tabela_selic['data'], format= '%d/%m/%Y')
tabela_selic['data'] = tabela_selic['data'].dt.strftime('%Y-%m-%d')
tabela_selic['valor'] = pd.to_numeric(tabela_selic['valor'])

#tabela_selic.to_csv('selic_2025.csv', index= False)


url_ipca =  'https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados?formato=json'

resposta_ipca = requests.get(url_ipca)

dados_ipca = resposta_ipca.json()

tabela_ipca = pd.DataFrame(dados_ipca)

tabela_ipca['data'] = pd.to_datetime(tabela_ipca['data'], format= '%d/%m/%Y')
tabela_ipca = tabela_ipca[tabela_ipca['data'].dt.year == 2025]
tabela_ipca['data'] = tabela_ipca['data'].dt.strftime('%Y-%m-%d')
tabela_ipca['valor'] = pd.to_numeric(tabela_ipca['valor'])

#tabela_ipca.to_csv('ipca_2025.csv', index= False)


url_dolar = 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.1/dados?formato=json&dataInicial=01/01/2025&dataFinal=31/12/2025'

resposta_dolar = requests.get(url_dolar)

dados_dolar = resposta_dolar.json()

tabela_dolar = pd.DataFrame(dados_dolar)

tabela_dolar['data'] = pd.to_datetime(tabela_dolar['data'], format= '%d/%m/%Y')
tabela_dolar['data'] = tabela_dolar['data'].dt.strftime('%Y-%m-%d')
tabela_dolar['valor'] = pd.to_numeric(tabela_dolar['valor'])

tabela_dolar.to_csv('dolar_2025.csv', index= False)