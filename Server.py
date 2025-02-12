from socket import *
import random

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', serverPort))
print('The server is ready to receive')
while True:
    serverName = "Server of Gena Chick"
    rand = random.randint(1,100)
    message, clientAddress = serverSocket.recvfrom(2048)
    modifiedMessage = message.decode()
    name, num = modifiedMessage.split(',')
    if int(num) < 1 or int(num) > 100:
        serverSocket.close()
    print(name)
    print(serverName)
    print(f"Client #: {int(num)}")
    print(f"Server #: {rand}")
    print(f"Sum: {int(num) + rand}")
    serverMessage = f"{serverName},{rand}"
    serverSocket.sendto(serverMessage.encode(),clientAddress)
    
