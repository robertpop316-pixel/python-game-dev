#Prog. to count total vowels & consonants in a string
a = input("enter a string - ")
vowel = 0
cons = 0
for i in range(0, len(a)):
    if (a[i]!=" "):
        if (a[i]=="a"or a[i]=="e"or a[i]=="i"or a[i]== "o" or a[i]=="u" or
            a[i]=="A"or a[i]=="E"or a[i]=="I"or a[i]== "O" or a[i]=="U"  ):
            vowel += 1
        else:
            cons += 1
print("total vowels = ", vowel)
print("total consonants = ", cons)

            
