import socket
import time


SERVER_HOST = "0.0.0.0" 
SERVER_PORT = 8080

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET , socket.SO_REUSEADDR , 1)

server_socket.bind(( SERVER_HOST, SERVER_PORT))

server_socket.listen(5)

print (f"Listening on port {SERVER_PORT}...")

#now ab hum accept karenge queue me jo element store hue hain
while True:
    client_socket, client_address = server_socket.accept()
    request = client_socket.recv(1500).decode()
    print(request)
    headers = request.split('\n')
    first_headers_components = headers[0].split()

    http_method = first_headers_components[0]
    path = first_headers_components[1]

    if path=='/':
        fin=open('index.html')
        content = fin.read()
        print(content[:100])
        fin.close()

        response = (
            'HTTP/1.1 200 OK\r\n'
            'Content-Type: text/html; charset=utf-8\r\n'
            '\r\n'
            + content
        )

        client_socket.sendall(response.encode("utf-8"))
        client_socket.close()