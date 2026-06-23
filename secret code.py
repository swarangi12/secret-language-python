import random
import string
choice=input("Encode or Decode (e/d):").lower()
word=input("Enter the text:")
words=word.split()
result=[]
if choice=="e":
    for word in words:
        if len(word)<3:
           result.append(word[::-1])
        else:
            rand1=''.join(random.choices(string.ascii_letters,k=3))
            rand2=''.join(random.choices(string.ascii_letters,k=3))
            result.append(rand1+word[1:]+word[0]+rand2)
            print("Encoded"," ".join(result))
elif choice=="d":
    for word in words:
        if len(word)<3:
            result.append(word[::-1])
        else:
            temp=word[3:-3]
            result.append(temp[-1]+temp[:-1])
            print("Decoded"," ".join(result))
else:
    print("Invalid choice")
