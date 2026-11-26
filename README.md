Este projeto foi desenvolvido com o objetivo de tratar, validar, processar e visualizar indicadores econômicos brasileiros referentes ao ano de 2025, utilizando dados disponibilizados pelo Banco Central do Brasil.

O objetivo foi reunir os indicadores Selic, IPCA e dólar em uma única base mensal, permitindo visualizar e comparar seus valores ao longo do ano de 2025.

As tecnologias utilizadas no projeto foram Python, para a coleta e o tratamento dos dados disponibilizados pelas APIs do BCB, com a utilização das bibliotecas Requests e Pandas. Após essa etapa, os arquivos foram exportados em CSV e importados para o SQL, onde realizei as validações, os agrupamentos mensais, os cálculos das médias e o cruzamento dos indicadores por meio de JOIN. Por fim, utilizei o Power BI para organizar e apresentar os resultados em um relatório visual.
