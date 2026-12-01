letter="A"
key=3

number=ord(letter) - 65     #Z->90-65=25
shifted=(number+key)%26       #(25+3)%26=28%26=2
result=chr(shifted+65)      #2+65=67->C

print(letter,"->", result)