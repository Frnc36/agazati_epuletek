import random

def feladat2():
    print("II/A, B, C:\n")
    vellista = []
    i = 0
    while i < 7:
        dobas = random.randint(0,1)
        if dobas == 1:
            dobas = "ÍRÁS"
        else:
            dobas = "FEJ"
        vellista.append(dobas)
        i += 1

    i = 0
    while i < len(vellista):
        if i < len(vellista) - 1:
            print(vellista[i], end="-")
        else:
            print(vellista[i])
        i += 1
    return vellista

def fejek_szama(vellista = []):
    i = 0
    db = 0
    while i < len(vellista):
        if vellista[i] == "FEJ":
            db += 1
        i += 1
    return db

def konzol_kiir(fejdarab):
    print("II/D, E:\n")
    print(f"\tA fejek száma:",fejdarab)

def file_kiir(fejdarab):
    file = open("fejek.txt", "w", encoding="UTF-8")
    file.write("II/F:\n\tA fejek száma: " + str(fejdarab))
    file.close()
