#!/usr/bin/python

import socket,sys
versao = 1.1
print ("PortScaner %.1f"%versao)

if len(sys.argv) <= 1:
	print ("MODO DE USO: python PortScaner1.py IP\nEXEMPLO: python PortScaner1.py 172.16.1.10")
elif len(sys.argv) > 2:
	print ("Teremos mais comandos em breve")
	print ("MODO DE USO: python PortScaner1.py IP\nEXEMPLO: python PortScaner1.py 172.16.1.10")
else:
	for port in range(1,65535):
		ms = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
		if ms.connect_ex((sys.argv[1], port)) == 0:
			print ("IP:",sys.argv[1],"Porta: %d [ABERTA]"%port)
			ms.close()
