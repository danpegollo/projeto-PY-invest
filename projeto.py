import math
import random
import datetime
import statistics
import locale

def entradas():
    capital_inicial = float(input("Coloque o seu capital inicial: "))
    aporte_mensal = float(input("Coloque o seu aporte mensal: "))
    prazo_investimentos = int(input("Coloque o prazo de investimento em meses: "))
    CDI_anual = int(input("Coloque o percentual do CDI anual: "))
    CDI_aplicado_CDB = int(input("Coloque o percentual do CDI aplicado ao CDB: "))
    CDI_aplicado_LCI = int(input("Coloque o percentual do CDI aplicado ao LCI/LCA: "))
    rentabilidade_mensal_FII = int(input("Coloque o percentual da rentabilidade mensal do FII: "))
    meta_Financeira = float(input("Coloque a meta financeira desejada: "))

    if capital_inicial <= 0 or aporte_mensal < 0 or prazo_investimentos < 0:
        print("Os valores não são permitidos, coloque números positivos.")
        exit()

    return (capital_inicial, aporte_mensal, prazo_investimentos, 
            CDI_anual, CDI_aplicado_CDB, CDI_aplicado_LCI, 
            rentabilidade_mensal_FII, meta_Financeira)

def converter_taxa(CDI_anual):
    taxa_decimal = CDI_anual / 100
    CDI_mensal = (1 + taxa_decimal) ** (1/12) - 1
    return CDI_mensal

def calcular_Poupanca(capital_inicial, aporte_mensal, prazo_investimentos):
    taxa = 0.005

    montante_capital = capital_inicial * (1 + taxa) ** prazo_investimentos
    montante_aportes = aporte_mensal * (((1 + taxa) ** prazo_investimentos - 1) / taxa)

    liquido_poupanca = montante_capital + montante_aportes

    return liquido_poupanca

def calcular_CDB(capital_inicial, aporte_mensal, prazo_investimentos, CDI_mensal, CDI_aplicado_CDB):
    taxa_CDB = CDI_mensal * (CDI_aplicado_CDB / 100)

    if taxa_CDB == 0:
        montante_aportes = aporte_mensal * prazo_investimentos
    else:
        montante_aportes = aporte_mensal * (((1 + taxa_CDB) ** prazo_investimentos - 1) / taxa_CDB)

    total_investido = capital_inicial + (aporte_mensal * prazo_investimentos)
    montante_capital = capital_inicial * (1 + taxa_CDB) ** prazo_investimentos

    total_bruto = montante_capital + montante_aportes
    lucro = total_bruto - total_investido

    dias = prazo_investimentos * 30

    if dias <= 180:
        IR = 0.225
    elif dias <= 360:
        IR = 0.20
    elif dias <= 720:
        IR = 0.175
    else:
        IR = 0.15

    imposto = lucro * IR
    total_liquido_CDB = total_bruto - imposto

    return total_liquido_CDB

def calcular_LCI(capital_inicial, aporte_mensal, prazo_investimentos, CDI_mensal, CDI_aplicado_LCI):
    taxa_LCI = CDI_mensal * (CDI_aplicado_LCI / 100)

    montante_capital = capital_inicial * (1 + taxa_LCI) ** prazo_investimentos

    if taxa_LCI == 0:
        montante_aportes = aporte_mensal * prazo_investimentos
    else:
        montante_aportes = aporte_mensal * (((1 + taxa_LCI) ** prazo_investimentos - 1) / taxa_LCI)

    liquido_LCI = montante_capital + montante_aportes

    return liquido_LCI

def calcular_FII(capital_inicial, aporte_mensal, prazo_investimentos, rentabilidade_mensal_FII):
    taxa_FII = rentabilidade_mensal_FII / 100

    montante_capital = capital_inicial * (1 + taxa_FII) ** prazo_investimentos

    if taxa_FII == 0:
        montante_aportes = aporte_mensal * prazo_investimentos
    else:
        montante_aportes = aporte_mensal * (((1 + taxa_FII) ** prazo_investimentos - 1) / taxa_FII)

    valor_base = montante_capital + montante_aportes

    v1 = valor_base * (1 + random.uniform(-0.03, 0.03))
    v2 = valor_base * (1 + random.uniform(-0.03, 0.03))
    v3 = valor_base * (1 + random.uniform(-0.03, 0.03))
    v4 = valor_base * (1 + random.uniform(-0.03, 0.03))
    v5 = valor_base * (1 + random.uniform(-0.03, 0.03))

    resultados = [v1, v2, v3, v4, v5]

    media = statistics.mean(resultados)
    mediana = statistics.median(resultados)
    desvio_padrao = statistics.stdev(resultados)

    return media, mediana, desvio_padrao

def gerar_relatorio(capital_inicial, aporte_mensal, prazo_investimentos,
                   valor_poupanca, valor_cdb, valor_lci,
                   media_fii, mediana_fii, desvio_fii,
                   meta_financeira):

    data_atual = datetime.datetime.now()
    dias = prazo_investimentos * 30
    data_resgate = data_atual + datetime.timedelta(days=dias)

    try:
        locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
    except:
        locale.setlocale(locale.LC_ALL, '')

    def formatar(valor):
        return locale.currency(valor, grouping=True)

    total_investido = capital_inicial + (aporte_mensal * prazo_investimentos)

    melhor_valor = max(valor_poupanca, valor_cdb, valor_lci, media_fii)

    if melhor_valor == valor_poupanca:
        melhor = "Poupança"
    elif melhor_valor == valor_cdb:
        melhor = "CDB"
    elif melhor_valor == valor_lci:
        melhor = "LCI/LCA"
    else:
        melhor = "FII"

    if melhor_valor >= meta_financeira:
        meta_status = "Meta atingida ✅"
    else:
        meta_status = "Meta NÃO atingida ❌"

    def barra(valor):
        proporcao = valor / melhor_valor if melhor_valor > 0 else 0
        tamanho = int(proporcao * 50)
        return "█" * tamanho

    print("\n" + "="*60)
    print("📊 RELATÓRIO DE INVESTIMENTOS")
    print("="*60)

    print(f"📅 Data da simulação: {data_atual.strftime('%d/%m/%Y')}")
    print(f"📅 Data de resgate: {data_resgate.strftime('%d/%m/%Y')}")

    print("\n💰 Total investido:", formatar(total_investido))

    print("\n📈 RESULTADOS:")
    print(f"Poupança: {formatar(valor_poupanca)}")
    print(f"CDB: {formatar(valor_cdb)}")
    print(f"LCI/LCA: {formatar(valor_lci)}")
    print(f"FII (média): {formatar(media_fii)}")

    print("\n📊 Estatísticas FII:")
    print(f"Média: {formatar(media_fii)}")
    print(f"Mediana: {formatar(mediana_fii)}")
    print(f"Desvio padrão: {formatar(desvio_fii)}")

    print("\n🏆 Melhor investimento:", melhor)
    print("🎯", meta_status)

    print("\n📊 GRÁFICO COMPARATIVO:")
    print(f"Poupança  | {barra(valor_poupanca)}")
    print(f"CDB       | {barra(valor_cdb)}")
    print(f"LCI/LCA   | {barra(valor_lci)}")
    print(f"FII       | {barra(media_fii)}")

    print("="*60)


capital, aporte, prazo, CDI_anual, \
cdb_pct, lci_pct, fii_pct, meta = entradas()

CDI_mensal = converter_taxa(CDI_anual)

poup = calcular_Poupanca(capital, aporte, prazo)
cdb = calcular_CDB(capital, aporte, prazo, CDI_mensal, cdb_pct)
lci = calcular_LCI(capital, aporte, prazo, CDI_mensal, lci_pct)
media, mediana, desvio = calcular_FII(capital, aporte, prazo, fii_pct)

gerar_relatorio(capital, aporte, prazo,
                poup, cdb, lci,
                media, mediana, desvio,
                meta)