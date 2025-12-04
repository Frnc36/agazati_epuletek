class Epulet:
    def __init__(self,nev:str, varos:str,orszag:str,magassag:int,emelet:int,epult:int):
        self.nev = nev
        self.varos = varos
        self.orszag = orszag
        self.magassag = magassag
        self.emelet = emelet
        self.epult = epult

    def __str__(self):
        
        return f"{self.nev},{self.varos},{self.orszag},{self.magassag},{self.emelet},{self.epult}"
        