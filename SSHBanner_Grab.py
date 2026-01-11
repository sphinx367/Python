#!/usr/bin/python3

# source: Linux Basics for Hackers

import socket

# s=socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# list of ports to grab the "banner" from
  
# 22(ssh), 3306(mysql), 80 (apache2), 21 (vsftpd), 5432(postgresql), 25 (postfix) 
# vsftpd: sudo apt install vsftpd, service vsftpd status, sudo service vsftpd start, 
# sudo systemctl enable vsftp.service (auto start) 
# 

Ports = [22, 3306, 80, 5432, 21, 25, 5433] #last port 5433 non-existent, will fail and crash script

for Port in Ports: 

	s = socket.socket()
	print('This is the Banner for the Port')
	print(Port)	

	s.connect(("127.0.0.1", Port))

# service in above port MUST BE RUNNING, NOT BLOCKED by firewall, and address/port must be CORRECT
# otheriwse you'll get a "connection refused error 111..."
# 22: service ssh start; 3306: service mysql start;  80: service apache2 start
# IP address (MUST BE in quotes): "127.0.0.1" -> works (bypass FW?), "192.168.12.244" -> connex refused (FW??)

	answer=s.recv(1024)

	print(answer)

	s.close()



