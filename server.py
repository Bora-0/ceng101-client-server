import socket
host = "127.0.0.1"
port = 5000
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((host, port))
server_socket.listen(1)
print("Server is listening at 127.0.0.1:5000")
conn, addr = server_socket.accept()
print("Server is connected:", addr)
conn.sendall("Please enter first number".encode())
firstNumber = int(conn.recv(1024).decode())
conn.sendall("Please enter second number".encode())
secondNumber = int(conn.recv(1024).decode())
total = firstNumber + secondNumber
print(f"Numbers: {firstNumber} and {secondNumber} Result: {total}")
summessage = f"Result: {firstNumber} + {secondNumber} = {total}"
conn.sendall(summessage.encode())
conn.close()
server_socket.close()