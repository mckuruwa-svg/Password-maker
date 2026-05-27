import random
import string
len=int(input('password length >>>'))
characters = string.ascii_letters + string.digits + string.punctuation
password = ''.join(random.choice(characters) for i in range(len))
print ("Your new password is ",password)