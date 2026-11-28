f=open("poem.txt",'r')
c = f.read()
if('twinkle' in c):
    a = c.count('twinkle')
    print(f"twinkle is in the file {a} times.")

else:
    print("twinkle is not in the file.")    
f.close()