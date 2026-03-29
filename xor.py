
def xor_bytes(a, b):
    resultat = []
    for i in range(len(a)):
        resultat.append(a[i] ^ b[i])
    return bytes(resultat)
