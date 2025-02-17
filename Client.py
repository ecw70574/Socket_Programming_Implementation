from socket import *

serverName = 'localhost'
serverPort = 12000
# Create client socket
clientSocket = socket(AF_INET, SOCK_DGRAM)
while True:
    try:
        # Asking for user input within specified bounds
        num  = int(input("Enter integer between 1-100:"))
        break
    except ValueError:
        # If user input not within specified bounds
        print("Invalid input. Please enter an integer.")
print("Awaiting server response.")
name = "Client of Ella Wileman"
message = f"{name},{num}"
# Sending encoded message to server 
clientSocket.sendto(message.encode(), (serverName, serverPort))
serverMessage, serverAddress = clientSocket.recvfrom(2048)
# decode message recieved from server 
modServerMessage = serverMessage.decode()
# Only enters if branch if not error message from server 
if modServerMessage.__contains__(","):
    # receives comma-delimited message if correct input 
    serverName, serverNum = modServerMessage.split(',')
    print(name)
    print(serverName)
    print(f"Client #: {num}")
    print(f"Server #: {int(serverNum)}")
    print(f"Sum: {int(num) + int(serverNum)}")
else:
    # if incorrect input
    print(modServerMessage)
# Prints to inform that client socket is closing 
print("Client is closing.")
clientSocket.close()
