# Ping Simulator (Python Sockets)

A client/server program that works like the `ping` tool. The client sends 10 `ECHO-REQUEST` messages to the server, measures the round-trip time (RTT) of each reply, and prints loss and RTT statistics at the end. The server drops about 30% of messages on purpose to simulate packet loss on a real network.

I built this for **CSC 138: Computer Network Fundamentals** at Sacramento State (Fall 2026), Programming Assignment 1.

## Features
- **TCP sockets** (`AF_INET`, `SOCK_STREAM`)
- **Multiple clients at once:** the server gives each client its own thread
- **Simulated packet loss:** the server picks a random number for each message and drops about 30% of them
- **Timeouts:** the client waits up to 1 second for a reply before counting the message as lost
- **Statistics:** messages sent, received and lost, loss rate (%), and minimum, maximum and average RTT
- **Error handling:** a usage message prints if the wrong number of arguments is given
- The server stays on until you press **Ctrl+C**

## Files
| File | Description |
|---|---|
| `pingsvr.py` | Server: listens for clients, replies with `ECHO-RESPONSE` or drops the message |
| `pingcli.py` | Client: sends 10 `ECHO-REQUEST` messages and prints the results |

## Requirements
- Python 3
- No extra packages needed (only `socket`, `sys`, `time`, `random`, `threading`)

## How to Run
Start the server first, then run the client in another terminal.

**Server**
```bash
python3 pingsvr.py <port>
# example
python3 pingsvr.py 8001
```

**Client**
```bash
python3 pingcli.py <server_host> <server_port>
# example
python3 pingcli.py localhost 8001
```

The client and server can run on the same machine (`localhost`) or on two different machines.

## Sample Output

**Server**
```
$ python3 pingsvr.py 8001
Server listening on port: 8001
Packet loss - Message dropped.
Received from ('127.0.0.1', 50320) : ECHO-REQUEST 2
Received from ('127.0.0.1', 50320) : ECHO-REQUEST 3
Packet loss - Message dropped.
Received from ('127.0.0.1', 50320) : ECHO-REQUEST 5
...
```

**Client**
```
$ python3 pingcli.py localhost 8001
Request timed out for message ECHO-REQUEST 1
Received from ('127.0.0.1', 8001) : ECHO-RESPONSE - RTT: 3.72 ms
Received from ('127.0.0.1', 8001) : ECHO-RESPONSE - RTT: 1.4 ms
Request timed out for message ECHO-REQUEST 4
...

Ping statistics:
Packets: Sent = 10 , Received = 7 , Lost = 3 ( 30.0 % loss )

RTT statistics:
Minimum RTT: 0.51 ms, Maximum RTT: 3.72 ms, Average RTT: 1.54 ms
```
Your numbers will differ each run because packet loss is random.

## How It Works
1. The server binds to the given port, listens, and starts a new thread for every client that connects.
2. The client connects and sends `ECHO-REQUEST 1` through `ECHO-REQUEST 10`, starting a timer before each one.
3. For each message, the server picks a random number from 1 to 10. If it is 3 or lower, the message is dropped. Otherwise the server replies with `ECHO-RESPONSE`.
4. If a reply arrives within 1 second, the client calculates the RTT in milliseconds. If not, it prints a timeout message.
5. After all 10 messages, the client prints the statistics and closes the connection.

## What I Learned
- Setting up TCP client and server sockets (`bind`, `listen`, `accept`, `connect`, `send`, `recv`)
- Handling several clients at the same time with threads
- Using socket timeouts to detect lost packets
- Measuring round-trip time and calculating packet loss
