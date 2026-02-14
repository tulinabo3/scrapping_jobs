import requests
from bs4 import BeautifulSoup

url = 'https://www.julisha.cd/categories/emploi'
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Trouver toutes les divs qui contiennent les offres
    offres = soup.find_all('div', class_='p-0 bg-yellow hoverable z-depth-1 position-relative mb-3')
    
    for offre in offres:
        # Extraire le titre
        titre_div = offre.find('div', class_='ad-sm-title')
        if titre_div:
            titre = titre_div.get_text(strip=True)
            detail=offre.get_text(strip=True)
            offresDet=detail.replace(titre,'')
            print("\n")
            print(titre)
            print("----")
            print(offresDet)
        else:
            print("Titre non trouvé dans une offre.")
else:
    print('Erreur lors de la récupération de la page:', response.status_code)