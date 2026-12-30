# Description: This program is the Ping server, where it waits for 
# ECHO-REQUEST messages and responds with ECHO-RESPONSE messages.
# It is designed to drop 30% of messages to simulate packet loss but
# it also handles multiple clients at once.

import socket
import sys
import random
import threading


# Ensure user types all arguements correctly
#   if not, print error message
if len(sys.argv) != 2:
    print("Usage: python3 pingsvr.py <port>")
    sys.exit(1)

port = int(sys.argv[1])
random.seed()

# gives the ability to handle multiple clients at once
def handle_client(client_socket, client_address):
    while True:
        data = client_socket.recv(1024)

    # If no data is received, client is done
    #   break the loop and close the connection
        if not data:
            break

    # Will randomly decide whether to respond or not 
    #  packet loss part of assigment
        number = random.randint(1, 10)

        if number <= 3:
            print("Packet loss - Message dropped.")
        else:
            print("Received from", client_address, ":", data.decode())
            client_socket.send("ECHO-RESPONSE".encode())

    client_socket.close()  # close  connection with the client

# Create TCP socket and start listening for connections
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("0.0.0.0", port))
server_socket.listen(5)
print("Server listening on port:", port)



# Wait for clients unitil CTRL+C
try:
    while True:
        client_socket, client_address = server_socket.accept()
        t = threading.Thread(target=handle_client, args=(client_socket, client_address))
        t.daemon = True
        t.start()

#CTRL+C
except KeyboardInterrupt:
    print("\nServer stopped.")
    server_socket.close()
    sys.exit(0)