# # def day():
# #     print("day one")
# #     import platform
# #     import os
# #     print("info", platform.system())
# #     print("info", platform.node())
# #     print("info", platform.release())
# #     print("info", platform.machine())
# #     print("info", platform.version())
# #     print("info", platform.processor())
    
    
# #     os.system("ipconfig")
# #     import socket
# #     import getpass
    
# #     user=getpass.getuser()
# #     print(f"His name is:{user}")

# # day()
# # import requests
# # response = requests.get('https://jsonplaceholder.typicode.com/posts/1')
# # if response.status_code == 200:
# #     post = response.json()
# #     print('Titre:', post['title'])
# #     print('Contenu:', post['body'])


# import requests
# from bs4 import BeautifulSoup

# # URL de la page
# url = 'https://www.julisha.cd/categories/emploi'

# # Envoyer la requête
# response = requests.get(url)

# if response.status_code == 200:
#     soup = BeautifulSoup(response.text, 'html.parser')
    
#     # Ici, il faut analyser le HTML pour identifier la structure des offres
#     # Par exemple, si chaque offre est dans une div avec une classe spécifique
#     offres = soup.find_all('div', class_='p-0 bg-yellow hoverable z-depth-1 position-relative mb-3')
    
#     for offre in offres:
#         # Extraire les détails de chaque offre
#         titre = offre.find('div').text.strip()  # Exemple
#         # Vérifier si l'offre est valide et dans le domaine spécifique
#         # selon la structure du HTML
#         print(titre)
# else:
#     print('Erreur lors de la récupération de la page:', response.status_code)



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