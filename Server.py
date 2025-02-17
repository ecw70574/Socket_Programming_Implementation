from socket import *
import random

serverPort = 12000
# Creates server socket
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', serverPort))
print('The server is ready to receive')
condition = True
while condition == True:
    serverName = "Server of Gena Chick"
    # Generates random number 
    rand = random.randint(1,100)
    message, clientAddress = serverSocket.recvfrom(2048)
    # recieved client message and decodes
    modifiedMessage = message.decode()
    name, num = modifiedMessage.split(',')
    if int(num) < 1 or int(num) > 100:
        # Changes boolean in order to leave while loop if incorrect input
        #serverSocket.close()
        condition = False
        # Sends message to client that the server connection is closing
        outOfBounds_mssg = "Client Number is out of bounds. Server is closing..."
        # Encodes and sends message
        serverSocket.sendto(outOfBounds_mssg.encode(), clientAddress)
    else:
        # If user input is within specified bounds, server connection will stay open
        # And continue to recieve more messages from client
        print(name)
        print(serverName)
        print(f"Client #: {int(num)}")
        print(f"Server #: {rand}")
        print(f"Sum: {int(num) + rand}")
        serverMessage = f"{serverName},{rand}"
        serverSocket.sendto(serverMessage.encode(),clientAddress)
# Closes connection upon exiting while loop
serverSocket.close()
