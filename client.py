import socket

# Initiate client side socket
s = socket.socket()

# Set port
port = 40674

# Connect to the server
s.connect(('127.0.0.1', port))

print("Type commands: time, order status, contact information, connect, exit ")

while True: 
  message = input("> ")

  if message == "exit":
    break

  # Sends a message to the server and convert to bytes
  s.send(message.encode())

  # Recieve the servers response and convert to string
  print(s.recv(1024).decode())

# Close connection
s.close()