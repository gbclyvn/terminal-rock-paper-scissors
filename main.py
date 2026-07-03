data = ('rock', 'paper', 'scissors')


memorynum = id(object())
randm = memorynum % len(data)
correct = data[randm]
print(correct)
answer = input("What is your answer?").lower()


if correct == 'rock' and answer == 'paper':
    print('You Win!')
elif correct == 'paper' and answer == 'scissors':
    print('You Win!')
elif correct == 'scissors' and answer == 'rock':
    print('You Win!')
elif answer == correct:
    print('Draw')
else:
    print('You Lose')


