
#!/usr/bin/python3

print("a")
import socket 


# TCP_IP = "0.0.0.0" -> listen on ALL IP supposedly, but ONLY picks up data on http://localhost

# prompt user for input for TCP_IP ("input" produced a STR type)
TCP_IP = input("TCP_IP: 0.0.0.0? ") #only works (on localhost) if 0.0.0.0 is entered - no other hosts...

# prompt user for input for TCP_PORT and convert it to an INT type
TCP_PORT = int(input("TCP_PORT: 6996? 80 gives address already in use: ")) 


# TCP_PORT = 6996 #port 80 gives "address already in use" error even on localhost


BUFFER_SIZE = 100

print(TCP_IP, TCP_PORT, BUFFER_SIZE)

print('b')

s=socket.socket(socket.AF_INET, socket.SOCK_STREAM)

print('c')

s.bind((TCP_IP, TCP_PORT))

s.listen(1) 

print("d")

conn, addr = s.accept() # server "waits" here until connection is made from client
print('Connction: ', conn)
print('Address: ', addr)

print('e')

while True: 

	print("f")

	data=conn.recv(BUFFER_SIZE)
	if not data:
		print('no data...breaking')
		s.close() # close socket so we can use port 80 next time - doesn't work, but no add erros
		break
	
	print("g ... Received data: ", data) 
	conn.send(data)

print('h, end')

s.close() # close socket so we can use port 80 next time - doesn't work, but no addiitonal errors

conn.close()
