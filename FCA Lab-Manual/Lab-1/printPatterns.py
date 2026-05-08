# 1ST YEAR SZIC
# MUHAMMAD UMAR



# PART B

# 9 Write code to print a Left-Sided Star Triangle (grows left to right, 5 rows).
for i in range(1, 6):
    print('*' * i)




# 10 Write code to print a Right-Sided Star Triangle (stars aligned to the right, 5 rows)
for i in range(1, 6):
 print(' ' * (5-i) + '*' * i)


# 11 Write code to print an Inverted Left Triangle (starts with 5 stars, decreases by 1 each row).
for i in range(5, 0, -1):
 print('*' * i)


# 12 Write code to print a Number Triangle (prints 1, then 1 2, then 1 2 3, etc., 5 rows).
for row in range(1, 6):
  for num in range(1, row + 1):
      print(num, end=" ")
  print()
    




# age = int(input('Enter age: '))
# is_citizen = True
# if age >= 18:
#   if is_citizen:
#     print('You are eligible to vote.')
#   else:
#     print('You must be a citizen to vote.')
# else:
#   print('You are too young to vote.')
#   print(f'You need {18 - age} more year(s).')