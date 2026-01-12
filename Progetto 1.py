#-----------------------------SOFTWARE PER LIBRERIA DIGITALE-----------------------------

#Descrizione:
# Il seguente programma permette una gestione più semplice di informazioni riguardanti la libreria,
#come ad esempio: prestiti, utenti registrati, dettagli dei libri disponibili... il tutto suddiviso in varie parti
#per facilitare la comprensione delle funzioni implementate

#Parte 1: Strutturare variabili e tipi di dati

titolo = "I Viaggi di Gulliver"
Copie_disponibili = 5
Prezzo = 10.50
disponibile = True

print(f"""--------------LIBRO DI ESEMPIO------------

Titolo: {titolo}
Copie disponibili: {Copie_disponibili}
Prezzo: {Prezzo} Euro
Disponibilità: {disponibile}\n""")

#Parte 2: Struttura i dati creando la lista dei libri disponibili

Libri = ["Il Signore Degli Anelli", 
        "I Viaggi di Gulliver", 
        "Cambia l'Abitudine di Essere Te Stesso",
        "Harry Potter e la Pietra Filosofale",
        "La Storia Infinita"]

    #Crea un dizionario che associa ad ogni titolo un numero di copie disponibili

Copie = {"Il Signore Degli Anelli": 4 ,
         "I Viaggi di Gulliver": 5 , 
         "Cambia l'Abitudine di Essere Te Stesso": 3 ,
         "Harry Potter e la Pietra Filosofale": 1 ,
         "La Storia Infinita": 1}
    
    #Elenca gli utenti registrati alla biblioteca attraverso un set
Utenti_registrati = {"Giuseppe Verdi",
                     "Anna Neri",
                     "Mario Rossi",
                     "Luca Bianchi"}

print(f"LISTA DEI LIBRI DISPONIBILI: {Libri}\n")
      
print(f"COPIE DISPONIBILI: {Copie}\n")
      
print(f"UTENTI REGISTRATI: {Utenti_registrati})\n")

# Parte 3: Crea la classe Libro che si occupa di gestire l'oggetto e stampa le informazioni dei vari libri disponibili
class Libro:
    def __init__(self, titolo, autore, anno, copie_disponibili):
        self.titolo = titolo
        self.autore = autore
        self.anno = anno
        self.copie_disponibili = copie_disponibili
        
    def info(self):
        return f"{self.titolo} di {self.autore} ({self.anno})- COPIE DISPONIBILI: {self.copie_disponibili}"
    
    #Crea la classe utente e ne stampa le informazioni acquisite con il metodo scheda()
class Utente:
    def __init__(self, nome, età, id_utente):
        self.nome = nome
        self.età = età
        self.id_utente = id_utente
    
    def scheda(self):
        return f" Utente: {self.nome}  Età: {self.età} anni  ID: {self.id_utente}"
    
    #Crea la classe Prestito per controllare e gestire il materiale prestato 
class Prestito:
    def __init__(self, utente, libro, giorni):
        self.utente = utente
        self.libro = libro
        self.giorni = giorni

    def dettagli(self):
        print(f"Prestito di {self.giorni} giorni")
        print(f"Libro prestato: {self.libro.titolo} a {self.utente.scheda()}")


prestiti = []

 #Crea un'eccezione per fronteggiare un prestito di un libro già terminato
class LibroNonDisponibileError(Exception):
    pass

 #Parte4: Definisce la funzione per il controllo dei prestiti effettuati e stampa le informazioni

def presta_libro(utente , libro , giorni):
    if libro.copie_disponibili > 0:
        libro.copie_disponibili -= 1 

        prestito = Prestito(utente, libro, giorni)
        prestiti.append(prestito)

        print(f"Il libro: {libro.titolo} è stato prestato a {utente.nome}\n")
        return prestito
    else:
        raise LibroNonDisponibileError(f"ERRORE! Il libro: {libro.titolo} non è più disponibile!")

#--------------------LISTA DEI DATI--------------------------

libro2 = Libro ("I Viaggi di Gulliver", "Jonathan Swift", 1726, 5)
libro4 = Libro ("Harry Potter e la Pietra Filosofale", "J.K.Rowling",1997,1)
libro3 = Libro("Cambia l'Abitudine di Essere Te Stesso", "Dr. Joe Dispenza", 2012, 3)
libro1 = Libro("Il Signore Degli Anelli", "J.R.R Tolkien", 1955, 4)
libro5 = Libro("La Storia Infinita","Michael Ende", 1979, 1)

utente1 = Utente("Giuseppe Verdi", 20, "UT001")
utente2 = Utente("Mario Rossi", 19, "UT002")
utente3 = Utente("Anna Neri", 28, "UT004")
utente4 = Utente("Luca Bianchi", 18, "UT003")

print(f"-----------------SIMULAZIONE DEI PRESTITI---------------------\n")

try:
    presta_libro(utente1 , libro1, 21) #Libro prestato
    presta_libro(utente3, libro4, 10)  #Libro prestato
    presta_libro(utente2, libro5, 12)  #Libro prestato
    presta_libro(utente4, libro5, 7)   #Scatta l'errore per copie non più disponibili
    print()

except LibroNonDisponibileError as e:
    print(e)
    print()

print(f"-------------COPIE DISPONIBILI AGGIORNATE-------------\n")

print(libro1.info())
print()

print(libro2.info())
print()

print(libro3.info())
print()

print(libro4.info())
print()

print(libro5.info())
print()

print(f"-----------DETTAGLI PRESTITI EFFETTUATI--------------- \n")
for p in prestiti:
    p.dettagli()
    print()





    

    


    

    


    





