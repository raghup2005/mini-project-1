import random
import string
def generate_pass(length):
    char=string.ascii_letters+string.digits+string.punctuation
    password=""
    for i in range(length):
        password+=random.choice(char)
    return password
    
def main():
    print("password_generator")
    length= int(input("enter the length of pass:"))
    print("your password is:",generate_pass(length))
if __name__=="__main__":
    main()
    