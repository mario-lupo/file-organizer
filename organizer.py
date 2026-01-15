import os
import shutil

estensioni = {
    'Immagini': ['jpg', 'jpeg', 'png', 'gif'],
    'Documenti': ['pdf', 'docx', 'txt', 'xlsx'],
    'Video': ['mp4', 'avi', 'mov', 'mkv']
}

def ottieni_categoria(nome_file: str) -> str:
    """
    Restituisce la categoria di ogni file in base alla sua estensione.
    Se l'estensione è presente nel dizionario, restituisce la categoria corrispondente, altrimenti restituisce 'Altro'.

    Args:
        nome_file (str): il nome del file di cui si vuole ottenere la categoria
    Returns:
        str: categoria del file in questione
    """
    estensione = nome_file.split('.')[-1].lower()
    # aggiungo -1 perché non so se il file ha vari punti, quindi prendo l'ultima parte, quella dopo l'ultimo punto

    for categoria, lista in estensioni.items(): # ciclo sulle coppie chiave-valore del dizionario, le spacchetto e creo due variabili categoria e lista. Ad esempio, categoria sarà 'Immagini' e lista sarà ['.jpg', '.jpeg', '.png', '.gif'].
        if estensione in lista: # se l'estensione del file è presente nella lista delle estensioni di quella categoria
            return categoria # restituisco la categoria corrispondente
    
    return 'Altro' # se l'estensione non è presente in nessuna categoria, restituisco 'Altro'

def organizza_cartella(percorso_cartella: str) -> None:
    """
    Organizza i file in sottocartelle in base alla loro estensione.
    Crea una cartella per ogni categoria (se non esiste già, altrimenti non la crea) e sposta i file nella cartella corrispondente.
    Args:
        percorso_cartella (str): il percorso della cartella da organizzare
    Returns:
        None
    """
    tutti_i_file = os.listdir(percorso_cartella) # listdir crea una lista con i nomi di tutti i file presenti nel percorso specificato, quindi ad esempio se percorso_cartella è /dev/elementi, con all'interno 4 file, la lista conterrà ['file1.txt', 'file2.jpg', 'file3.mp4', 'file4.pdf']

    for nome_file in tutti_i_file:
        percorso = os.path.join(percorso_cartella, nome_file) # unisce il percorso della cartella con il nome del file. Ad esempio, se percorso_cartella è /dev/elementi e nome_file è file1.txt, il risultato sarà /dev/elementi/file1.txt. A che serve ottenere il percorso completo? Abbiamo usato listdir che ci dà solo il nome del file, ma per spostarlo o manipolarlo dobbiamo conoscere il percorso completo.
        # join è meglio di +: join si occupa di mettere gli slash giusti in base al sistema operativo (Windows, Linux, MacOS), quindi è più versatile. Gestisce slash doppi o mancanti automaticamente.

        # == salto le cartelle ==
        if os.path.isdir(percorso): # se è una cartella, salto al prossimo elemento
            continue
        
        # == ottengo la categoria del file ==
        categoria = ottieni_categoria(nome_file) # ottengo la categoria del file chiamando la funzione ottieni_categoria

        # == creo la cartella di destinazione se non esiste ==
        cartella_dest = os.path.join(percorso_cartella, categoria)
        os.makedirs(cartella_dest, exist_ok=True)
        
        # Sposta il file
        shutil.move(percorso, cartella_dest) # gli argomenti di shutil.move sono sempre il percorso di origine e il percorso di destinazione
        
        print(f"Spostato {nome_file} → {categoria}/")


# ESEGUI
organizza_cartella("C:\\Users\\User\\Desktop\\DEV\\elementi")  # Sostituisci con il percorso della cartella da organizzare


if __name__ == "__main__":
    print("=== File Organizer ===")
    percorso = input("Inserisci percorso cartella: ")
    
    # AGGIUNGI QUESTO:
    if not os.path.exists(percorso):
        print(f"❌ Errore: '{percorso}' non esiste!")
        exit(1)
    if not os.path.isdir(percorso):
        print(f"❌ Errore: '{percorso}' non è una cartella!")
        exit(1)
    
    print(f"\n📂 Organizzo: {percorso}\n")
    organizza_cartella(percorso)
    print("\n✅ Completato!")