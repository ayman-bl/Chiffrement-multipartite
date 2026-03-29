
import os
from partage import decouper_cle
from chiffrement import chiffrer, dechiffrer, afficher
 
message = "test ensibs 2026"
nb_participants = 3
 
cle = os.urandom(len(message.encode("utf-8")))
parts = decouper_cle(cle, nb_participants)
 
for i, p in enumerate(parts):
    print(f"part {i+1} : {p.hex()}")
 
chiffre = chiffrer(message, parts)
print(f"\nmessage chiffré : {chiffre.hex()}")
 
dechiffre = dechiffrer(chiffre, parts)
print(f"message déchiffré : {afficher(dechiffre)}")
 
print("\nsans la part du participant 2")
parts_incompletes = [parts[0], parts[2]]
tente = dechiffrer(chiffre, parts_incompletes)
print(f"résultat : {afficher(tente)}")