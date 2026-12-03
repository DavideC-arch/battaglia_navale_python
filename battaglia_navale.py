print("**** BATTAGLIA NAVALE ****")

#Init delle variabili
DIM_GRIGLIA = 5
NAVI_TOTALI = 3
COLPI_DISPONIBILI = 10

SIMBOLO_NAVE = "N"
SIMBOLO_ACQUA = "~"
SIMBOLO_MANCATO = "O"
SIMBOLO_COLPITO = "X"

colpi_rimasti = COLPI_DISPONIBILI
colpite = 0
navi_colpite = 0
navi_posizionate = 0


plancia_mare = []
plancia_tiri = []

# ==== FUNZIONI ==== #

#Crea la griglia
# #La def può prendere un input da fuori (parametro) e poi eventualmente restituire un valore all'esterno 
def crea_griglia(simbolo):
    griglia=[] #è utilizabile solamente dentro la funzione crea_griglia

#Nota, righe e colonne hanno le stesse dimensioni
    for i in range(DIM_GRIGLIA):
        nuova_riga = []
        for c in range(DIM_GRIGLIA):
            nuova_riga.append() #Vado  a creare una riga lunga DIM_GRIGLIA fatta del simbolo
        return griglia

def coordinata_valida(riga,colonna):
    if (riga > DIM_GRIGLIA or colonna > DIM_GRIGLIA or riga < 0 or colonna < 0):
        return False

def casella_occupata(riga,colonna):
    if plancia_mare[riga][colonna]== SIMBOLO_NAVE:
            return False


#Disponi le navi
def disponi_nave(riga, colonna):
    if not coordinata_valida(riga,colonna) or casella_occupata(riga,colonna):
        return False
    else:
        plancia_mare[riga][colonna]= SIMBOLO_NAVE
        return True
    

def stampa_griglia(plancia):
    pass

plancia_mare = crea_griglia(SIMBOLO_ACQUA)
plancia_tiri = crea_griglia(SIMBOLO_ACQUA)