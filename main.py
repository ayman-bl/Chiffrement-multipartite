import secrets
from partage import decouper_cle
from chiffrement import chiffrer, dechiffrer

message = "virement de 5000 euros vers le compte de marc"
nb_participants = 3

cle = secrets.token_bytes(len(message.encode("utf-8")))
parts = decouper_cle(cle, nb_participants)

for i, p in enumerate(parts):
    print(f"part {i+1} : {p.hex()}")

chiffre = chiffrer(message, parts)
print(f"\nmessage chiffré : {chiffre.hex()}")

dechiffre = dechiffrer(chiffre, parts)
print(f"message déchiffré : {dechiffre}")

print("\n--- sans la part du participant 2 ---")
parts_incompletes = [parts[0], parts[2]]
tente = dechiffrer(chiffre, parts_incompletes)
print(f"résultat : {tente}")
