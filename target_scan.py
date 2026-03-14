# Exemplo de lógica para extrair origens e empresas para Campos do Jordão
import re

def extrair_dados_viagem(texto_do_post):
    # Regex para capturar cidades/estados e telefones (DDD indica a região)
    padrao_ddd = r"\(?(\d{2})\)?\s?9?\d{4}-?\d{4}"
    padrao_preco = r"R\$\s?(\d+[\d,.]*)"
    
    ddd = re.search(padrao_ddd, texto_do_post)
    preco = re.search(padrao_preco, texto_do_post)
    
    # Mapeamento simples de DDD para Estado para classificar sua lista
    ddd_map = {"11": "SP", "21": "RJ", "31": "MG", "41": "PR"}
    
    regiao = ddd_map.get(ddd.group(1), "Outro") if ddd else "Desconhecido"
    
    return {
        "destino": "Campos do Jordão",
        "regiao_origem": regiao,
        "ddd_contato": ddd.group(1) if ddd else None,
        "preco_estimado": preco.group(1) if preco else "Sob consulta"
    }

# Exemplo de entrada vinda de um scraper de rede social ou site de anúncios
post_exemplo = "Excursão para Campos do Jordão saindo de BH! R$ 250,00. Reservas: (31) 98888-8888"
print(extrair_dados_viagem(post_exemplo))

#Origem (Estado/Cidade),    Empresa/Organizador,   Data,  Frequência,  Preço Médio,  Status Legal (ANTT)
#MG (Belo Horizonte),       TransMinas Turismo,    15/06, Semanal,     R$ 280,       Sim
#SP (São José dos Campos),  Vans do Vale,          12/06, Diário,      R$ 60,        Sim
#RJ (Resende),              Rio-Campos Excursões,  20/06, Quinzenal,   R$ 150,       Pendente
#PR (Curitiba),             Sul Viagens,           05/07, Mensal,      R$ 400,       Sim