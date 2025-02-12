from socket import *
import random

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', serverPort))
print('The server is ready to receive')
condition = True
while condition == True:
    serverName = "Server of Gena Chick"
    rand = random.randint(1,100)
    message, clientAddress = serverSocket.recvfrom(2048)
    modifiedMessage = message.decode()
    name, num = modifiedMessage.split(',')
    if int(num) < 1 or int(num) > 100:
        #serverSocket.close()
        condition = False
        outOfBounds_mssg = "Client Number is out of bounds. Server is closing..."
        serverSocket.sendto(outOfBounds_mssg.encode(), clientAddress)
    else:
        print(name)
        print(serverName)
        print(f"Client #: {int(num)}")
        print(f"Server #: {rand}")
        print(f"Sum: {int(num) + rand}")
        serverMessage = f"{serverName},{rand}"
        serverSocket.sendto(serverMessage.encode(),clientAddress)
serverSocket.close()
