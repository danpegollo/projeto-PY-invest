**PyInvest** - Simulador de investimento com análise estatística e relatório profissional

Uma plataforma de educação financeira deseja lançar um simulador didático para comparar modalidades de investimento populares no Brasil. O objetivo é construir um motor matemático e analítico robusto, capaz de aplicar juros compostos, simular riscos de mercado e tomar decisões inteligentes baseadas em regras tributárias vigentes.


O objetivo não é criar um sistema interativo complexo, mas um motor matemático e analítico, capaz de:

•	Aplicar corretamente juros compostos
•	Simular risco de mercado
•	Calcular indicadores estatísticos
•	Gerar relatório profissional formatado no padrão brasileiro
•	Exibir projeção do investimento

O sistema deve operar sem uso de laços, reforçando o domínio de expressões matemáticas e uso de bibliotecas padrão.

**OBJETIVO DO PROJETO**

Construir um programa modularizado que compare a evolução financeira de um capital investido em:

1\.	CDB
2\.	LCI/LCA
3\.	Poupança
4\.	FII (com simulação de risco)

Gerar um relatório completo.



**BIBLIOTECAS OBRIGATÓRIAS**

import math
import random
import datetime
import statistics
import locale


**MODULARIZAÇÃO** 

O código deve ser estruturado obrigatoriamente através de funções (def). Não será aceito código solto no escopo global. Exemplos de funções necessárias, crie o que for e achar necessário:

•	converter\_taxa: Para conversão de taxas anuais em mensais.

•	calcular\_cdb, calcular\_lci, calcular\_fii: Para os cálculos específicos de cada modalidade.

•	gerar\_relatorio: Para a formatação final e exibição dos gráficos.



**ESTRUTURAS DE DECISÃO**

O simulador deve utilizar lógica condicional para as seguintes regras:

1\.	Validação de Dados: O programa deve verificar se as entradas (Capital, Aporte, Prazo) são positivas. Caso contrário, deve informar o erro e interromper a execução.

2\.	Tabela Regressiva de IR (CDB): O imposto sobre o lucro do CDB deve ser calculado dinamicamente com base no prazo:

o	Até 180 dias: 22,5%
o	De 181 a 360 dias: 20%
o	De 361 a 720 dias: 17,5%
o	Acima de 720 dias: 15%

3\.	Análise de Desempenho: Ao final, o sistema deve comparar os resultados e indicar qual investimento obteve a maior rentabilidade líquida.


**ENTRADAS OBRIGATÓRIAS**

O programa deve solicitar:

1\.	Capital inicial (R$)

2\.	Aporte mensal (R$)

3\.	Prazo do investimento (em meses)

4\.	CDI anual (%)

5\.	Percentual do CDI aplicado ao CDB (%)

6\.	Percentual do CDI aplicado à LCI/LCA (%)

7\.	Rentabilidade mensal esperada do FII (%)

8\.	Meta financeira desejada (R$)



**REGRAS DE CÁLCULO**



1\. Conversão do CDI Anual para Mensal (Composta)

Não pode dividir por 12.

Fórmula correta:

imensal=(1+ianual)1/12−1



2\. Total Investido

Total\_Investido=Capital+(Aporte×Meses)



3\. CDB

•	Aplicar percentual do CDI informado.
•	Calcular juros compostos.
•	Aplicar 15% de imposto apenas sobre o lucro.
•	O imposto não incide sobre o capital investido.


4\. LCI/LCA

•	Aplicar percentual do CDI informado.
•	Juros compostos.
•	Isento de imposto.


5\. Poupança

•	Considerar rendimento fixo de 0,5% ao mês.
•	Aplicar juros compostos.


6\. FII com Simulação Estatística

Para representar o risco de mercado:

•	Gerar cinco cálculos independentes, cada um contendo:
o	Aplicação de juros compostos.
o	Uma variação final aleatória entre -3% e +3%.
•	Os cinco valores devem ser utilizados diretamente nas funções da biblioteca statistics para calcular:
o	Média
o	Mediana
o	Desvio padrão
O valor oficial do FII exibido no relatório será a média estatística.


7\. Formatação Monetária

Utilizar locale para formatar todos os valores no padrão brasileiro: R$ 12.345,67


8\. Data de Resgate

Utilizar datetime para:

•	Obter a data atual.
•	Calcular a data estimada de resgate considerando 30 dias por mês.


RELATÓRIO FINAL OBRIGATÓRIO

O relatório deve conter obrigatoriamente:

•	Data da simulação
•	Data estimada de resgate
•	Total investido
•	Valor final de cada modalidade
•	Estatísticas do FII (média, mediana, desvio padrão)
•	Indicador da meta financeira 	


REPRESENTAÇÃO GRÁFICA OBRIGATÓRIA

O relatório deve incluir gráficos de barras textuais (ASCII) para cada modalidade. Para evitar o estouro da linha em valores altos, deve-se aplicar uma lógica de escala dinâmica:

•	Proporcionalidade: Identifique o maior valor final entre todos os investimentos simulados.
•	Limite de tela: O maior valor deve ser representado por uma barra de exatamente 50 blocos █.
•	Cálculo proporcional: As demais modalidades devem ter suas barras calculadas proporcionalmente ao maior valor (Regra de Três).
•	Restrição: Proibido o uso de laços de repetição (for/while) para a construção das barras; utilize a multiplicação de strings.