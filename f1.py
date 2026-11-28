with open("practice.txt","w") as f:
    f.write("Hi everyone \nwe are learning File I/O \nusing Java \nI like programming in Java.")

with open("practice.txt","r") as f:
    data = f.read()

new_data = data.replace("Java","Python")
print(new_data)

with open("practice.txt","w") as f:
    f.write(new_data)
def check_for_word():
    word = input("enter any word you want to find:")
    with open("practice.txt","r") as f:
        data = f.read()

        if(data.find(word) != -1):
            print(f"{word} is in the file")
        else:
            print(f"{word} is not in the file")
        data2 = data.find(word)
        print(f"The index is:{data2}")          

check_for_word()        

def check_for_line():
    word = input("enter any word you want to find:")
    data = True
    line = 1
    with open("practice.txt","r") as f:
        while data:
            data = f.readline()
            if(word in  data):
                print(line)
            line +=1

check_for_line()
