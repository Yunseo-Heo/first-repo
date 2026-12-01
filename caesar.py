letter="A"
key=3

number=ord(letter)      #A -> 65
shifted=number + key        #65+3=68
result=chr(shifted)     #68 -> D

print(letter, "->", result)