import secrets
from xor import xor_bytes

def decouper_cle(cle, nb_participants):
    parts = []
    xor_cumulatif = cle

    for i in range(nb_participants - 1):
        part = secrets.token_bytes(len(cle))
        parts.append(part)
        xor_cumulatif = xor_bytes(xor_cumulatif, part)

    parts.append(xor_cumulatif)
    return parts
