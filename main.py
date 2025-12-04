import bevzetes
import sorozat
import epuletek
#bevzetes.feladat1()

# vellista = sorozat.feladat2()
# fejdarab = sorozat.fejek_szama(vellista)
# sorozat.konzol_kiir(fejdarab)
# sorozat.file_kiir(fejdarab)

epulet_lista = epuletek.fajlbeolvasas()
epuletek.epuletek_szama(epulet_lista)
epuletek.lab555(epulet_lista)
epuletek.oreg(epulet_lista)