import socket

HOST = "0.0.0.0"   # Listen on all available network interfaces
PORT = 5000
BUFFER_SIZE = 1024

# UDP socket: SOCK_DGRAM means connectionless datagram communication.
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

clients = set()

print(f"UDP chat server is running on port {PORT}...")
print("Waiting for client messages. Press Ctrl+C to stop.")

try:
    while True:
        data, address = server.recvfrom(BUFFER_SIZE)
        message = data.decode("utf-8", errors="replace").strip()

        if message == "/quit":
            clients.discard(address)
            print(f"{address} left the chat.")
            continue

        # Any sender that sends a message becomes a known client.
        clients.add(address)
        print(f"{address}: {message}")

        # Broadcast the message to every known client, including sender.
        outgoing = f"{address[0]}:{address[1]} says: {message}".encode("utf-8")
        for client_address in list(clients):
            try:
                server.sendto(outgoing, client_address)
            except OSError as error:
                print(f"Could not send to {client_address}: {error}")

except KeyboardInterrupt:
    print("\nServer shutting down...")
finally:
    server.close()