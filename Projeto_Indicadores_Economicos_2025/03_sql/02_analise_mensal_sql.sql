SELECT strftime('%Y-%m',s.data)as Mês, s.media_selic as 'Média Selic(%)',
i.valor as 'IPCA(%)', d.media_dolar as 'Média Dólar(R$)' from 
               (SELECT data, ROUND(AVG(valor),2) 
               AS media_selic from  selic_2025
               GROUP by strftime('%m', data)) s
join ipca_2025 i
ON s.data = i.data
JOIN (SELECT data, ROUND(AVG(valor),4) 
      as media_dolar from dolar_2025
      GROUP by strftime('%m',data)) d
on strftime('%Y-%m', d.data) = strftime('%Y-%m', i.data);
