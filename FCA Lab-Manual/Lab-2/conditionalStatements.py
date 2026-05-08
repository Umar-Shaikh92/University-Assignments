# 1ST YEAR SZIC
# MUHAMMAD UMAR




# TASK 1: Simple if Statement
# Write a program that asks the user to enter their age. If the age is 18 or above, print 'You are an adult.' Test with age = 20 and age = 15 and note what happens each time.
age = int(input('Enter Your Age!'))

if age >= 18:
    print('You are an adult')
    
# If we enter age 20, so it print 'You are an adult'.
# If we enter age 15, so nothing happens in this case.    
    
    
    




# TASK 2: if-else: Pass or Fail
# Take a student's marks as input. If marks are 50 or above, print 'Result: PASS' and 'Congratulations!'. Otherwise print 'Result: FAIL' and 'Better luck next time.' Run the program for marks = 72 and marks = 38.

marks = int(input('Enter your marks!'))

if marks >= 50:
    print('Congratulations, You are PASS🥳')
else:
    print('You are FAIL😔, Better luck next time')
    
# If we enter marks 72, so it shows 'Congratulations, You are PASS🥳'.
# If we enter marks 38, so it shows 'You are FAIL😔, Better luck next time'.







# TASK 3: if-elif-else: Grade Calculator
# Write a grade calculator using if-elif-else. Grading rule: 90 and above = A+, 80-89 = A, 70-79 = B, 60-69 = C, 50-59 = D, below 50 = F. Input marks from the user and print the grade and a one-line remark. Test with at least three different marks.

marks = int(input('Enter marks: '))
if marks >= 90:
    grade = 'A+' ; remark = 'Outstanding'
elif marks >= 80:
    grade = 'A' ; remark = 'Excellent'
elif marks >= 70:
    grade = 'B' ; remark = 'Good'
elif marks >= 60:
    grade = 'C' ; remark = 'Satisfactory'
elif marks >= 50:
    grade = 'D' ; remark = 'Needs Improvement'
else:
    grade = 'F' ; remark = 'Fail'
print(f'Grade: {grade} - {remark}')







# TASK 4: Nested if: ATM Withdrawal
# Simulate an ATM system using nested if. The correct PIN is 1234 and the account balance is Rs. 10,000 Ask the user for the PIN. If correct, ask for the withdrawal amount. If the amount is valid (> 0) and within balance, deduct it and print the remaining balance. Handle wrong PIN, invalid amount, and insufficient funds separately.


pin = int(input('Enter Your PIN!'))
correctPin = 1234
accountBalance = 10000
 
if pin == correctPin:
    withdrawalAmount = int(input('Enter Withdrawal Amount!'))
    if withdrawalAmount <= 0:
        print('Invalid Amount')
    elif withdrawalAmount > accountBalance:
        print('Insufficient Balance')
    elif withdrawalAmount <= accountBalance:
        currentBalance = accountBalance - withdrawalAmount
        print('Now, your remaining balance is', currentBalance)
else:
    print('Incorrect PIN')







# Task 5: Conceptual Question
# Answer in your own words (2-3 sentences each): (a) What is the difference between if-else
# and if-elif-else? (b) Why do we use nested if statements? Give one real-life example of
# each.

# So the difference between 'if-else' and 'if-elif-else' is, in 'if-else' we only cheked a single condition if true so print our successful result, if false so print our else result but the main point is that, here always one of two  block always be excute.

# And if we talking about 'if-elif-else' statement so here we can checked multiple conditions if 'if' block is not true so it would checked 'elif' if 'elif' is not true, it checked another 'elif', if non of the elif is not true so it would run 'else'.

# So now the question is why we use 'nested-if-statements', basically we used 'nested-if-statements' to checked condition and its sub condition so let understand it wth example, like if a student come to university, if the previous condition is true so we can checked is he completed his assignment or not.