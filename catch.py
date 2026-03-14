import requests
from bs4 import BeautifulSoup
import json

class BuscadorExcursoes:
    def __init__(self, destino_alvo):
        self.destino = destino_alvo
        self.resultados = []

    def buscar_em_agregador(self, url_site):
        # Simulação de uma requisição a um site de excursões/fretamento
        # Onde a busca é feita apenas pelo destino no campo de query
        params = {'q': f'excursao para {self.destino}'}
        
        try:
            resposta = requests.get(url_site, params=params)
            sopa = BeautifulSoup(resposta.text, 'html.parser')
            
            # Localizando os cartões de viagem (exemplo genérico de seletores HTML)
            cards = sopa.find_all('div', class_='trip-card')
            
            for card in cards:
                viagem = {
                    "empresa": card.find('h3', class_='company-name').text.strip(),
                    "origem_encontrada": card.find('span', class_='origin').text.strip(),
                    "destino_confirmado": self.destino,
                    "data": card.find('div', class_='date').text.strip(),
                    "preco": card.find('span', class_='price').text.strip(),
                    "link": card.find('a')['href']
                }
                self.resultados.append(viagem)
                
        except Exception as erro:
            print(f"Erro ao acessar {url_site}: {erro}")

    def salvar_dados(self):
        with open(f'excursoes_{self.destino}.json', 'w', encoding='utf-8') as f:
            json.dump(self.resultados, f, indent=4, ensure_ascii=False)

# Exemplo de uso
buscador = BuscadorExcursoes("Santos")
# Aqui você adicionaria as URLs dos portais de turismo ou buscadores
# buscador.buscar_em_agregador("https://exemplo-portal-turismo.com.br/busca")
# buscador.salvar_dados()

#ID,  Destino, Origem Detectada,    Empresa/Organizador,   Data Partida,  Preço Médio
#101, Santos,  Curitiba - PR,       TransTurismo,          20/05/2026,    "R$ 180,00"
#102, Santos,  Campinas - SP,       Excursões do João,     21/05/2026,    "R$ 90,00"
#103, Santos,  Belo Horizonte - MG, ViajeBem,              19/05/2026,    "R$ 250,00"