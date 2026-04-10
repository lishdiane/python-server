Readme socket · MD
Copy

# Socket Client/Server — Prototype
 
## Overview
 
Before building the full networking integration for the D-Lish Creations mobile app, I built this small TCP socket program to understand the fundamentals of client/server communication. The goal was to learn how data is sent and received over a network before working with higher-level tools like HTTP and Flask.
 
The server listens for incoming connections and responds to a set of predefined commands. The client connects to the server, sends commands, and prints the responses to the console.
 
**To run:**
 
Start the server first:
```
python server.py
```
 
Then in a separate terminal start the client:
```
python client.py
```
 
Available commands:
- `time` — returns the current date and time
- `order status` — returns a mock order status
- `contact information` — returns phone, email, and chat info
- `connect` — connects you with a customer service agent
- `exit` — closes the connection
 
 
---
 
## Network Communication
 
This project uses a **client/server** architecture.
 
Communication is over **TCP** using Python's built-in `socket` library. The server listens on **port 40674**.
 
Messages are sent as plain **encoded strings** (UTF-8). The client sends a command, the server reads it, matches it to a handler, and sends a string response back.
 
---
 
## Development Environment
 
- Python 3
- Visual Studio Code
- Python `socket` and `datetime` standard libraries — no external dependencies required
 
---
 
## Useful Websites
 
* [Python Socket Documentation](https://docs.python.org/3/library/socket.html)
* [Python datetime Documentation](https://docs.python.org/3/library/datetime.html)
 
---
 
## Future Work
 
* Add support for multiple simultaneous clients using threading
* Replace plain string commands with JSON formatted messages
* Upgrade to the Flask HTTP server for easier integration with mobile clients