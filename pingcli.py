# Description: This program allows users to ping an IP address. 
# It will send 10 ECHO-REQUEST messages to server and it will measure
# the RTT of each response and will print the results.

import socket
import sys
import time


# Chhecking to make sure ALL arguements are passed cocrrectly
#   if not, print error message``
if len(sys.argv) != 3:
    print("Usage: python3 pingcli.py <server_ip> <server_port>")
    sys.exit(1)

svr_ip = sys.argv[1]
svr_port = int(sys.argv[2])

# Create TCP socket and connect to server
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((svr_ip, svr_port))
server_address = (socket.gethostbyname(svr_ip), svr_port)  # get server address IP + Port
# server_address = client_socket.getpeername() # get server address IP + Port

# Wait only for a seocnd for server to respond
#   if no response, program will timeout
client_socket.settimeout(1)


sent = 0        # how many messages were sent
received = 0    # number of replies
rtt_list = []   # RTT times

# send 10 messages - MUST
for i in range(1,11):
    message = "ECHO-REQUEST " + str(i)

    start = time.time()  # start timer
    client_socket.send(message.encode())
    sent = sent + 1


    try:
        reply = client_socket.recv(1024)
        end = time.time()  # end timer

        rtt = (end - start) * 1000  # calculate RTT in milliseconds
        rtt_list.append(rtt)  # add RTT to list
        received = received + 1
        print("Received from", server_address, ":", reply.decode(), "- RTT:", round(rtt, 2), "ms")

    except socket.timeout:
        print("Request timed out for message", message)

client_socket.close()  # closing socket after each message

# Print results
lost = sent - received
loss = (lost / sent) * 100

print("\nPing statistics:")
print("Packets: Sent =", sent, ", Received =", received, ", Lost =", lost, "(", round(loss, 2), "% loss )")

print("\nRTT statistics:")
if received > 0:
    print("Minimum RTT:", round(min(rtt_list), 2), "ms,", "Maximum RTT:", round(max(rtt_list), 2), "ms,", "Average RTT:", round(sum(rtt_list) / len(rtt_list), 2), "ms")
else:
    print("No replies received.")