import socket
import threading

SERVER_HOST = "127.0.0.1"  # Change to the server computer's IP for LAN use
SERVER_PORT = 5000
BUFFER_SIZE = 1024

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = (SERVER_HOST, SERVER_PORT)
running = True

def receive_messages():
    """Listen continuously for messages sent by the server."""
    global running
    while running:
        try:
            data, _ = client.recvfrom(BUFFER_SIZE)
            print("\n" + data.decode("utf-8", errors="replace"))
            print("Message: ", end="", flush=True)
        except OSError:
            break

# A background thread allows receiving while the user is typing.
receiver = threading.Thread(target=receive_messages, daemon=True)
receiver.start()

print(f"Connected to UDP chat server at {SERVER_HOST}:{SERVER_PORT}")
print("Type a message and press Enter. Type /quit to leave.")

try:
    while True:
        message = input("Message: ").strip()
        if not message:
            continue

        client.sendto(message.encode("utf-8"), server_address)

        if message == "/quit":
            break
except (KeyboardInterrupt, EOFError):
    try:
        client.sendto(b"/quit", server_address)
    except OSError:
        pass
finally:
    running = False
    client.close()
    print("Client closed.")