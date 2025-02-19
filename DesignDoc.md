Overview:
	This folder contains two scripts Client.py and Server.py. When the scripts are run in tandem (see README.md on how to run these programs together) the client can send a user inputted number to the server. The server will then choose a random number and display the numbers and their sum. The server will then send its number to the client where the client will display the numbers and their sum and then close.

Constraints/Error Handling:
        The client and servers number must be between 1 and 100 inclusive. If a user inputs a number out of bounds the server and client will close, after printing messages informing the user that the constraint was violated. If the user inputs something other than an integer, the server will stay open and they will be prompted to try again.

Implementation Details:
        We used python so we could model our setup after the example given in the textbook. (see page 156-158 in 8th edition of course textbook)
	Initial setup implemented by: Gena
	Client.py implemented by: Ella
	Server.py implemented by: Gena
	Constraint handling implemented by: Ella
	Error handling and testing implemented by: Ella and Gena

Testing Samples:
 	Client Output Example:
	       Enter integer between 1-100:100
	       Awaiting server response.
	       Client of Ella Wileman
	       Server of Gena Chick
	       Client #: 100
	       Server #: 54
	       Sum: 154
	       Client is closing.
	Server Output Example:
	       The server is ready to receive
	       Client of Ella Wileman
	       Server of Gena Chick
	       Client #: 100
	       Server #: 54
	       Sum: 154

 