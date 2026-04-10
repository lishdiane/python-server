import socket
from datetime import datetime

# initiate socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("Socket successfully created")

# Set port 
port = 40674

# Bind socket to port 
s.bind(('', port))
print ("socket binded to %s" %(port))

# Start listening with 5 max connections
s.listen(5)
print ("socket is listening")

# Funtion to handle different requests
def handle_request(data): 
  data = data.strip().lower() 

  if data == "time":
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
  
  elif data == "order status":
    return "Your order is currently in progress."
  
  elif data == "contact information":
    return "Phone: 555-5555 Email: dlishcreations@gmail.com Chat: Type Connect"
  
  elif data == "connect":
    return "connecting you with a customer service agent"
  
  else:
    return "Unknown command"
  
# Wait to accept client connection
while True:
  c, addr = s.accept()
  print ('Got connection from', addr)

  while True:

    # Recieve data from client and convert to string
    data = c.recv(1024).decode()
    print("Client says:", data)

    # If client disconnects break out of chat
    if not data:
      break

    # Send response to client and convert to bytes
    c.send(handle_request(data).encode())

  # Close connection
  c.close()
