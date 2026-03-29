
from xor import xor_bytes
 
def chiffrer(message, parts):
    resultat = message.encode("utf-8")
    for part in parts:
        resultat = xor_bytes(resultat, part)
    return resultat
 
def dechiffrer(msg_chiffre, parts):
    resultat = msg_chiffre
    for part in parts:
        resultat = xor_bytes(resultat, part)
    return resultat
 
def afficher(msg_bytes):
    try:
        return msg_bytes.decode("utf-8")
    except:
        return f"[illisible] {msg_bytes.hex()}"