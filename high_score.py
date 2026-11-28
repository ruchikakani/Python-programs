import random

def game():
    print("It'a game!")
    s = random.randint(1,50)

    with open("hs.txt") as f:
       hs= f.read()

    print(f"Your score:{s}")

    if hs==" ":
        hs=0
    else:
        hs = int(hs)  

    if(s > hs):
        with open("hs.txt","w") as f:
            f.write(str(s))

    
game()    