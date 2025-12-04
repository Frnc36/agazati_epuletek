from Epulet import Epulet

epulet_lista = []
def fajlbeolvasas():
    f = open("epulet.txt", "r", encoding="UTF-8")
    f.readline()
    txt_lista = f.readlines()
    f.close()

    i = 0
    while i < len(txt_lista):
        sor = txt_lista[i].strip().split("$")
        epulet = Epulet(sor[0], sor[1], sor[2], (sor[3]), int(sor[4]), int(sor[5]))
        epulet_lista.append(epulet)
        i += 1
    return epulet_lista


def epuletek_szama(epulet_lista):
    db = 0
    while db < len(epulet_lista):
        db += 1
    print(f"III/A, B:\n\tAz épületek száma: {db}")

def lab555(epulet_lista = []):
    i = 0
    nagyobb = 0
    while i < len(epulet_lista):
        if epulet_lista[i].magassag > str(555/3.280839895):
            nagyobb += 1
        i += 1
    print(f"III/C:\n\tAz 555 lábnál magasabb épületek száma: {nagyobb}")
    

def oreg(lista):
    i = 1
    oreg = lista[0]
    while i < len(lista):
        if lista[i].epult < oreg.epult:
            oreg = lista[i]
        i += 1
    print(f"III/D:\n\tA legöregebb épület országa: {oreg.orszag}")
