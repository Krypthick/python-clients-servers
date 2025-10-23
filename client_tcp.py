# Source : https://pymotw.com/2/socket/tcp.html

import socket
import sys

# Create a TCP/IP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect the socket to the port where the server is listening
server_address = ('10.20.61.15', 10000)
print('Connexion TCP a %s sur le port %s' % server_address)
sock.connect(server_address)

try:
    print('Tape ON ou OFF pour commander la LED. Tape QUIT pour quitter.')
    while True:
        try:
            cmd = input('> ').strip()
        except (KeyboardInterrupt, EOFError):
            print('\nInterruption, fermeture.')
            break

        if not cmd:
            continue
        up = cmd.upper()
        if up == 'QUIT':
            print('Fermeture demandee.')
            break
        if up not in ('ON', 'OFF'):
            print('Commande invalide — utiliser ON, OFF ou QUIT.')
            continue

        try:
            sock.sendall((up + '\n').encode())
        except Exception as e:
            print('Erreur envoi:', e)
            break

        try:
            data = sock.recv(255)
            if not data:
                print('Serveur deconnecte.')
                break
            print('Recu :', data.decode().strip())
        except Exception as e:
            print('Erreur reception:', e)
            break

finally:
    print('Fermeture du socket TCP')
    sock.close()