from catch import BuscadorExcursoes
from target_scan import extrair_dados_viagem
import json

def orquestrar_busca(destino):
    print(f"--- Iniciando Busca para: {destino} ---")
    
    # 1. Instancia o buscador (catch.py)
    buscador = BuscadorExcursoes(destino)
    
    # 2. Simula a coleta de dados (Aqui entrariam as URLs reais)
    # Supondo que o buscador preencheu self.resultados com dados brutos
    buscador.buscar_em_agregador("https://exemplo-turismo.com.br/vendas")
    
    resultados_refinados = []

    # 3. Orquestra a "conversa" entre os arquivos
    for viagem_bruta in buscador.resultados:
        # Usamos a lógica do target_scan para enriquecer os dados
        # Passamos, por exemplo, o campo 'empresa' ou 'descricao' para extrair DDD/Preço
        texto_para_analise = f"{viagem_bruta['empresa']} - Contato no site. Preço: {viagem_bruta['preco']}"
        
        dados_extraidos = extrair_dados_viagem(texto_para_analise)
        
        # Mescla os dados estruturados do catch com a inteligência do target_scan
        viagem_completa = {
            **viagem_bruta,
            "regiao_origem": dados_extraidos["regiao_origem"],
            "ddd_contato": dados_extraidos["ddd_contato"]
        }
        
        resultados_refinados.append(viagem_completa)

    return resultados_refinados

if __name__ == "__main__":
    # Execução do fluxo completo
    dados_finais = orquestrar_busca("Santos")
    
    # Salva o resultado consolidado
    with open('consolidado_viagens.json', 'w', encoding='utf-8') as f:
        json.dump(dados_finais, f, indent=4, ensure_ascii=False)
        
    print(f"Sucesso! {len(dados_finais)} rotas processadas e enriquecidas.")