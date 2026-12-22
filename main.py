import socket
import time


SERVER_HOST = "0.0.0.0" 
SERVER_PORT = 8080

routes = {
    "/": {
        "GET": "index.html"
    },
    "/about":{
        "GET":"about.html"
    }

}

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

    if path not in routes:
        status = "404 Not Found"
        content = "<h1>404 - Page Not Found</h1>"

    elif http_method not in routes[path]:
        status = "405 Method Not Allowed"
        content = "<h1>405 - Method Not Allowed</h1>"

    else :
        status = "200 OK"
        filename = routes[path][http_method]
        with open(filename, 'r', encoding="utf-8") as fin:
            content = fin.read()


    response = (
        f'HTTP/1.1 {status}\r\n'
        'Content-Type: text/html; charset=utf-8\r\n'
        f"Content-Length: {len(content.encode('utf-8'))}\r\n"
        "connection: close\r\n"
    )
    if status == "405 Method Not Allowed":
        response+=f"Allow: {', '.join(routes[path])}\r\n"

    response += "\r\n" + content

    client_socket.sendall(response.encode("utf-8"))
    client_socket.close()