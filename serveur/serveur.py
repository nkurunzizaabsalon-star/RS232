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
    tampon = b""
    while True:
        c = ser.read(1)
        if not c:
            continue
        if c in (b"\r", b"\n"):
            if tampon:
                return tampon.decode(errors="replace").strip()
            continue
        tampon += c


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


identifie = False

try:
    while True:
        message = lire_ligne()
        print("Reçu    :", message)
        champs = message.split(";")

        if len(champs) == 3 and champs[0] == "ID":
            autorisation = verifier_identite(champs[1], champs[2])
            if autorisation:
                identifie = True
                envoyer("OK;" + autorisation)
            else:
                identifie = False
                envoyer("ERREUR;identification")
        elif len(champs) == 2 and champs[0] == "LIRE":
            if identifie:
                commande_lire(champs[1].lower())
            else:
                envoyer("ERREUR;non identifie")
        else:
            envoyer("ERREUR;commande inconnue")
except KeyboardInterrupt:
    print("Arrêt du serveur")
finally:
    ser.close()
    cur.close()
    db.close()