import random

def save(mac):
    with open("macadresses.txt" , "a") as file:
        file.write(mac  + "\n")



def mac_gen():
    charset = "0123456789ABCDEF"
    mac = ""

    for i in range(6):
        mac = mac + random.choice(charset) + random.choice(charset)

        if i < 5:
            mac = mac + "-"

    return mac
for i in range (1,8):


    print("Generated MAC Address:", mac_gen())
  