# Partie serveur du TP RS232
# Étudiant 2 : liaison série et base de données "voitures"

import serial
import mysql.connector

# Seules ces tables peuvent être lues par le client
TABLES_AUTORISEES = ["capteurs", "mesurandes", "mesure"]

db = mysql.connector.connect(host="localhost", user="root",
                             password="", database="voitures",
                             autocommit=True)
cur = db.cursor()

ser = serial.Serial("COM1", 9600, bytesize=8, parity="N",
                    stopbits=1, timeout=1)
print("Serveur RS232 prêt. En attente... (Ctrl + C pour arrêter)")


def envoyer(texte):
    ser.write((texte + "\n").encode())
    print("Envoyé  :", texte)


def lire_ligne():
    brut = ser.read_until(b"\r")
    return brut.decode(errors="replace").strip()


def verifier_identite(nom, mdp):
    cur.execute("SELECT autor_User FROM user "
                "WHERE nom_User = %s AND mdp_User = SHA2(%s, 256)",
                (nom, mdp))
    ligne = cur.fetchone()
    return ligne[0] if ligne else None


def commande_lire(table):
    if table not in TABLES_AUTORISEES:
        envoyer("ERREUR;table inconnue")
        return
    cur.execute("SELECT * FROM " + table)
    for ligne in cur.fetchall():
        envoyer(";".join(str(valeur) for valeur in ligne))
    envoyer("FIN")


def commande_ajout(nom, emplacement):
    try:
        cur.execute("INSERT INTO capteurs (nom_Capteur, emplacement) "
                    "VALUES (%s, %s)", (nom, emplacement))
        envoyer("OK;ajout")
    except mysql.connector.Error:
        envoyer("ERREUR;base")


def commande_maj(num, emplacement):
    try:
        cur.execute("UPDATE capteurs SET emplacement = %s "
                    "WHERE num_Capteur = %s", (emplacement, num))
        if cur.rowcount > 0:
            envoyer("OK;maj")
        else:
            envoyer("ERREUR;introuvable")
    except mysql.connector.Error:
        envoyer("ERREUR;base")


# NOUVEAU : suppression d'un capteur
def commande_suppr(num):
    try:
        cur.execute("DELETE FROM capteurs WHERE num_Capteur = %s", (num,))
        if cur.rowcount > 0:
            envoyer("OK;suppr")
        else:
            envoyer("ERREUR;introuvable")
    except mysql.connector.Error:
        envoyer("ERREUR;base")


identifie = False
droit = ""

try:
    while True:
        message = lire_ligne()

        if not message:
            continue

        print("Reçu    :", message)
        champs = message.split(";")

        if len(champs) == 3 and champs[0] == "ID":
            autorisation = verifier_identite(champs[1], champs[2])
            if autorisation:
                identifie = True
                droit = autorisation
                envoyer("OK;" + autorisation)
            else:
                identifie = False
                droit = ""
                envoyer("ERREUR;identification")
        elif len(champs) == 2 and champs[0] == "LIRE":
            if identifie:
                commande_lire(champs[1].lower())
            else:
                envoyer("ERREUR;non identifie")
        elif (len(champs) == 4 and champs[0] == "AJOUT"
              and champs[1].lower() == "capteurs"):
            if not identifie:
                envoyer("ERREUR;non identifie")
            elif droit != "admin":
                envoyer("ERREUR;droits insuffisants")
            else:
                commande_ajout(champs[2], champs[3])
        elif (len(champs) == 4 and champs[0] == "MAJ"
              and champs[1].lower() == "capteurs"):
            if not identifie:
                envoyer("ERREUR;non identifie")
            elif droit != "admin":
                envoyer("ERREUR;droits insuffisants")
            else:
                commande_maj(champs[2], champs[3])
        # NOUVEAU : SUPPR;capteurs;numero
        elif (len(champs) == 3 and champs[0] == "SUPPR"
              and champs[1].lower() == "capteurs"):
            if not identifie:
                envoyer("ERREUR;non identifie")
            elif droit != "admin":
                envoyer("ERREUR;droits insuffisants")
            else:
                commande_suppr(champs[2])
        else:
            envoyer("ERREUR;commande inconnue")
except KeyboardInterrupt:
    print("Arrêt du serveur")
finally:
    ser.close()
    cur.close()
    db.close()