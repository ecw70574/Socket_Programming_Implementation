from socket import *

serverName = 'localhost'
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_DGRAM)
while True:
    try:
        num  = int(input("Enter integer between 1-100:"))
        break
    except ValueError:
        print("Invalid input. Please enter an integer.")
print("Awaiting server response.")
name = "Client of Ella Wileman"
message = f"{name},{num}" 
clientSocket.sendto(message.encode(), (serverName, serverPort))
serverMessage, serverAddress = clientSocket.recvfrom(2048)
modServerMessage = serverMessage.decode()
if modServerMessage.__contains__(","):
    serverName, serverNum = modServerMessage.split(',')
    print(name)
    print(serverName)
    print(f"Client #: {num}")
    print(f"Server #: {int(serverNum)}")
    print(f"Sum: {int(num) + int(serverNum)}")
else: 
    print(modServerMessage)
print("Client is closing.")
clientSocket.close()
