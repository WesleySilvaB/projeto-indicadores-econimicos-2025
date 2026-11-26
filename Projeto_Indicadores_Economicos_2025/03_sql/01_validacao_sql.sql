SELECT * from selic_2025 WHERE data ISNULL OR valor ISNULL;
SELECT * from dolar_2025 WHERE data ISNULL OR valor ISNULL;
SELECT * from ipca_2025 WHERE data ISNULL OR valor ISNULL;

SELECT data,COUNT(data) as quantidade from dolar_2025
GROUP by data HAVING quantidade > 1;
SELECT data,COUNT(data) as quantidade from ipca_2025
GROUP by data HAVING quantidade > 1;
SELECT data,COUNT(data) as quantidade from selic_2025
GROUP by data HAVING quantidade > 1;


