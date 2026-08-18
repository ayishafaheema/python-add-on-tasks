num=12345
reversed_num=int()
while num:
    last_digit=num%10
    reversed_num=reversed_num*10 + last_digit
    num=num//10
print(reversed_num)
