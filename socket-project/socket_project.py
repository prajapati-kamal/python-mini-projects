import socket

try:
    ip = socket.gethostbyname("facebook.com")
    print(ip)


except socket.gaierror:
    print("please provide a valid domain name ")    