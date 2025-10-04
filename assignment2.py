x = "admin"
y = "1234"

username= input("username : ")  

password=input("password  :  ")

c=0
while ((username != x or password != y) and c<3):
    print("wrong username or password")
    username= input("username : ") 
    print (username)
    password=input("password : ")
    print(password)
    c=c+1
if(username == x and password == y):
    print("you are logged in")
    x=input("enter a number : ")
    x=int(x)

    for i in range(2,x):
        for j in range(2,i):
            if(i%j==0):
                break
            if(j==i-1):
                print(i)
    
else:
    print("you are locked out")


