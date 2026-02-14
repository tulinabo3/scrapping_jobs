
import requests
from bs4 import BeautifulSoup

url = 'https://www.mediacongo.net/emplois.html'
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Trouver tous les <tr>
    lignes = soup.find_all('tr')
    
    for ligne in lignes:
        tds = ligne.find_all('td')
        if len(tds) > 1:
            td_valid = tds[0]
            # Vérifier si cette <td> a la classe exacte
            classes_td = td_valid.get('class', [])
            if "tdclas" in classes_td and "clas1" in classes_td:
                # La deuxième <td> contient le titre
                td_offre = tds[1]
                a_tag = td_offre.find('a')
                if a_tag:
                    strong_tag = a_tag.find('strong')
                    if strong_tag:
                        titre = strong_tag.get_text(strip=True)
                        print(titre)
else:
    print('Erreur lors de la récupération de la page:', response.status_code)