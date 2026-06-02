import socket

SERVER_IP = "" 
SERVER_PORT = 9973

server_socket = socket.AF_INET, socket.SOCK_DGRAM
sock = socket.socket(*server_socket)
sock.bind((SERVER_IP, SERVER_PORT))

clients = set()

print(f"--- Server Chatroom UDP Aktif di Port {SERVER_PORT} ---")

while True:
    try:
        data, client_address = sock.recvfrom(1024)
        message = data.decode('utf-8')
        
        if client_address not in clients:
            clients.add(client_address)
            print(f"[Sistem] Client has joined {client_address[0]}#{client_address[1]}")
            
        if message == "JOIN_SIGNALS":
            continue
            
        # 1. Cetak di layar server sendiri
        print(f"{client_address[0]}#{client_address[1]} > {message}")
        
        # 2. Format pesan yang akan dibroadcast ke client tetangga
        # Contoh hasil: "127.0.0.1#54321 > Halo semua"
        broadcast_msg = f"{client_address[0]}#{client_address[1]} > {message}"
        
        # 3. Kirim ke semua client lain
        for client in clients.copy():
            if client != client_address:
                try:
                    sock.sendto(broadcast_msg.encode('utf-8'), client)
                except:
                    pass
                    
    except ConnectionResetError:
        pass
    except Exception as e:
        print(f"Server error: {e}")