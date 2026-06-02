import socket
import threading
import sys

SERVER_IP = "127.0.0.1" 
SERVER_PORT = 9973
server_addr = (SERVER_IP, SERVER_PORT)

client_socket = socket.AF_INET, socket.SOCK_DGRAM
sock = socket.socket(*client_socket)

# Kirim sinyal join awal ke server
sock.sendto("JOIN_SIGNALS".encode('utf-8'), server_addr)

def receive_messages():
    while True:
        try:
            data, _ = sock.recvfrom(1024)
            # Menghapus baris kosong akibat input (prompt "> ") saat ada chat masuk
            sys.stdout.write("\r" + data.decode('utf-8') + "\n> ")
            sys.stdout.flush()
        except:
            break

recv_thread = threading.Thread(target=receive_messages, daemon=True)
recv_thread.start()

print("--- Selamat Datang di Chatroom UDP ---")
print("Ketik pesanmu di bawah dan tekan Enter...")
print("-" * 40)

try:
    sys.stdout.write("> ")
    sys.stdout.flush()
    while True:
        msg = input()
        if msg.strip():
            # Mengirim murni isi pesan saja, biarkan server yang melabeli IP#Port kita
            sock.sendto(msg.encode('utf-8'), server_addr)
            
            sys.stdout.write("> ")
            sys.stdout.flush()
except KeyboardInterrupt:
    print("\nKeluar dari chatroom.")
    sock.close()
    sys.exit()