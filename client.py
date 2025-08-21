import threading
from tkinter import *
import socket

client= socket.socket(socket.AF_INET,socket.SOCK_STREAM)
host="localhost"
port=8085
add=((host,port))
client.connect(add)
print("Connected...")

def recieve_messages():
    while True:
        try:
            fullmessage=client.recv(1024).decode()
            text.config(state="normal")
            text.insert(END, fullmessage + "\n")
            text.config(state="disabled")
            text.see(END)
        except Exception as e:
            print("error at",e)
            break

def send_message():
    message = entry.get()
    if not message.strip():
        return
    try:
        client.send(message.encode("utf-8"))
        text.config(state="normal")
        text.insert(END, f"You: {message}\n")
        text.config(state="disabled")
        text.see(END)
        entry.delete(0, END)
    except Exception as e:
        print("error at", e)



username=input("Enter username: ")
client.send(username.encode("utf-8"))


window=Tk()

window.title("Multi-client Chat ")

text= Text(window)
text.pack()

entry= Entry(window)
entry.pack()


button= Button(window,text="send",command=send_message)
button.pack(pady=(0,10))

client_thread= threading.Thread(target=recieve_messages)
client_thread.start()

window.mainloop()

