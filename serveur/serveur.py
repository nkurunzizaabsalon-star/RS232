# Partie serveur du TP RS232
# Étudiant 2 : lecture du port série et base de données "voitures"

import serial

print("Serveur RS232 : démarrage")

ser = serial.Serial("COM1", 9600, bytesize=8, parity="N",
                    stopbits=1, timeout=2)
print("Port ouvert :", ser.name)

ser.write(b"test\n")
reponse = ser.readline()
print("Reçu :", reponse)

ser.close()