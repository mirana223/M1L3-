import random
import time

chars = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
while True:

    pass_length = int(input("kaç? "))
    pasword = "" 
    for i in range(pass_length):
        pasword += random.choice(chars)
    print(pasword)

