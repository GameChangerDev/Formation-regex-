##########################                 Apprendre les regex                          ##########################
##########################            Pattern de recherche de texte                     ##########################

import re
# métacaractères essentiels voir la docstring du module re
text = "Mon numéro est 123-456-7890"
resultat = re.findall(r"\d+", text)
#result = re.match(r"^\w", text)

# Quantifieurs
text = "Les couleurs: rouge, vert, bleu et rouge"

result = re.findall(r"\w+", text)#  recupération de tous les mots
result = re.findall(r"\w{4}", text) # Recupération des 4 premières lettres des mots
print(result)

# Ancres et Positions
anchors = {
    r"^": "Début de chaîne",
    r"$": "Fin de chaîne",
    r"\b": "Limite de mot",
    r"\B": "Non-limite de mot"
}

# Validation d'e-mail simple
def validate_email(email):
    pattern = r"^\w+@\w+\.\w+$"# r"^\w+@gmail|@yahoo\.\w+$"
    return bool(re.match(pattern, email)) # On Vérifie si le pattern match avec l'email et bool retourne un booleén relatif

email = "aofnsguydfgdbusvgbhdv@gmail.com"
email2 = "aofnsguydfgdbus@vgbhdvgmail.com"
print(validate_email(email), validate_email(email2), sep="\n\n")

# recherche de mots entiers
text = "chat chien chaton"
result = re.findall(r"\bchat\b", text)# trouve chat en début et en fin de mot
print(result)

#           Groupes et captures
# groupe capturant
text = "John: 30 ans, Marie: 25 ans"
pattern = r"(\w+):\s*(\d+)\s*ans"

matches = re.findall(pattern, text) # [('john', '30'), ('Marie', '25')]
print(matches)

#  groupe nommés
pattern_named = r"(?P<name>\w+):\s*(?P<age>\d+)\s*ans"
# match = re.search(pattern_named, text)
# if match:
#     print(match.group("name"))
#     print(match.group("age"))

# Alternative et conditions
# Opérateur OR
pattern = r"rouge|vert|bleu"
text = "J'aime le rouge et le vert"
result = re.findall(pattern, text) # ['rouge', 'vert']

print(result)

# Groupe non-capturants
pattern = r"(?:https|ftp)://([^/\s]+)"

#                   Lookahead et Lookbehind
# Loakahead positif
text = "python3 python2 python"
result = re.findall(r"python(?=\d)", text)# python suivi d'un chiffre
print(result)

# Lookahead négatif
re.findall(r"python(?!\d)", text)

# Lookbehind positif
text = "100€ 200$ 150€"
result = re.findall(r"(?<=)\d+(?=€)", text)# ['100', '150']

# Lookbehind négatif
result = re.findall(r"(?<!\$)\d+", text)
print(result)

#                Réference arrière
text = "le chien chien court"
pattern = r"\b(\w+)\s+\1\b"
result = re.findall(pattern, text)#        ['chien']
print(result)

# Remplacement avec référence
result = re.sub(r"(\d{2})/(\d{2})/(\d{4})", r"\3-\2-\1", "25/12/2023")
print(result)