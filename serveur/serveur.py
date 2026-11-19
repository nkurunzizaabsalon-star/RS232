# Partie serveur du TP RS232
# Étudiant 2 : liaison série et base de données "voitures"

import serial
import mysql.connector

db = mysql.connector.connect(host="localhost", user="root",
                             password="", database="voitures")
cur = db.cursor()

ser = serial.Serial("COM1", 9600, bytesize=8, parity="N",
                    stopbits=1, timeout=1)
print("Serveur RS232 prêt. En attente... (Ctrl + C pour arrêter)")


def envoyer(texte):
    ser.write((texte + "\n").encode())
    print("Envoyé  :", texte)


def verifier_identite(nom, mdp):
    cur.execute("SELECT autor_User FROM user "
                "WHERE nom_User = %s AND mdp_User = SHA2(%s, 256)",
                (nom, mdp))
    ligne = cur.fetchone()
    return ligne[0] if ligne else None


try:
    while True:
        brut = ser.readline()
        if not brut:
            continue
        message = brut.decode(errors="replace").strip()
        print("Reçu    :", message)

        champs = message.split(";")
        if len(champs) == 3 and champs[0] == "ID":
            autorisation = verifier_identite(champs[1], champs[2])
            if autorisation:
                envoyer("OK;" + autorisation)
            else:
                envoyer("ERREUR;identification")
        else:
            envoyer("ERREUR;commande inconnue")
except KeyboardInterrupt:
    print("Arrêt du serveur")
finally:
    ser.close()
    cur.close()
    db.close()