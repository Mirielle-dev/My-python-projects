import random
#We imported the random function#

#Lists were chosen to store data, and all data was stored as strings#
letters= [ 'a','b','c','d','e','f','g','h','i',
           'j','k','l','m','n','o','p','q','r',
           's','t','u','v','w','x','y','z',
           'A','B','C','D','E','F','G','H','I',
           'J','K','L','M','N','O','P','Q','R',
           'S','T','U','V','W','X','Y','Z' ]

numbers= ['0','1','2','3','4','5','6','7','8','9']

symbols= ['!','@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_']
print("************************************")
print ("Welcome to my password generator!")
print("************************************")

nr_letters =int(input(" Enter the number of letters you would like in your password:\n"))
nr_numbers = int(input(" Enter how many numbers you would like in your password:\n"))
nr_symbols = int(input("Enter how many symbols wou would like in your password:\n"))

password_list= []

for char in range(1, nr_letters+1):
    password_list.append(random.choice(letters))

for char in range(1, nr_numbers+1):
    password_list.append(random.choice(numbers))

for char in range(1, nr_symbols+1):
    password_list.append(random.choice(symbols))
#random.shuffle is used to reorganize order of the elements in the list#
random.shuffle(password_list)

password= ''
for char in password_list:
    password += char
    print("char", char)
#.join is used to join or to bring together the elements of a list#
pwd = ''.join(password_list)
print(f"Your random password to use is: {pwd}")




