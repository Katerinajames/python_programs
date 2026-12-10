score = 0

def check_guess(guess, answer):
    global score
    
    # We control if the user wishes to stop playing
    if guess.lower() in ['quit', 'stop', 'σταμάτα', 'έξοδος', 'exit']:
        return False   
    
    if guess.lower() == answer.lower():
        print('Correct answer!')
        score += 1
    else:
        print(f"Wrong animal. The correct answer is: {answer}")
    
    return True   

print('Guess the Animal!')
print('Write "quit", "stop", to stop playing\n')

# Question list 
questions = [
    ('Which bear lives at the North Pole?', 'polar bear'),
    ('Which is the fastest land animal?', 'cheetah'),
    ('Which is the largest animal?', 'blue whale')
]

for question, answer in questions:
    guess = input(question + ' ')
    
    continue_game = check_guess(guess, answer)
    
    if not continue_game:
        print("\n User stopped the game.")
        break
else:
    print("\n All the questions are answered ")

print(f"\n The final score is : {score}")
