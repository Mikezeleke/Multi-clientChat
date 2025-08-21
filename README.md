# Multi-client Chat Application

A Python chat application with a client-server architecture. It allows multiple clients to connect, enter a username, and chat via a GUI interface

## Features

- Server-Client architecture using Python 'socket' library
- Prompts the user for a username in the terminal after connecting
- Launches a GUI chat window for sending and receiving messages
- Supports multiple clients connecting to the server (run multiple client scripts)
- Real time messaging between connected clients

## Requirements

-Python 3.x
-Standard Python libraries
   - 'tkinter' (GUI)
   - 'socket' (networking)
   - 'threading' (handling multiple clients)

## Installation

1. Clone the repository

git clone https://github.com/Mikezeleke/Multi-clientChat.git

## Usage

### 1. Start the Server

python server.py
- The server will start and wait for client connections.
- Keep this terminal open while client connects

### 2. Start a client
python client.py
- client will connect to the server
- Enter a username when prompted in the terminal
- A GUI chat window will open for sending and receiving messages

### 3. Connect Multiple clients
python client.py
-To chat with multiple clients, open additional terminals and run client.py again

### 4. Chatting
- Use the GUI chat window to send and receive messages
- Messages from both clients will display in real-time and including the username for the client on the opposite end


