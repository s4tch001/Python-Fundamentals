questions = ("How many elements are in the periodic table? ",
             "Which animal lays the largest eggs? ",
             "What is the most abundant gas in Earth's atmosphere? ",
             "How many bones are in the human body? ",
             "Which planet in the solar system is the hottest? ")
options = (("A. 116",
            "B. 117",
            "C. 118",
            "D. 119"),
           ("A. Whale",
            "B. Crocodile",
            "C. Elephant",
            "D. Ostrich"),
           ("A. Nitrogen",
            "B. Oxygen",
            "C. Carbon-Dioxide",
            "D. Hydrogen"),
           ("A. 206",
            "B. 207",
            "C. 208",
            "D. 209"),
           ("A. Mercury",
            "B. Venus",
            "C. Earth",
            "D. Mars"))
answers = ("C", "D", "A", "A", "B")
guesses = []
score = 0
question_num = 0

for index, question in enumerate(questions):
    print('----------------------------------------------------------------------')
    question_num += 1
    print(f'Question #{question_num}: {question}')
    for option in options[index]:
        print(option)
    user_answer = input('Your answer? ').upper()
    guesses.append(user_answer)
    if user_answer == answers[index]:
        score += 1
        print('Correct!')
    else:
        print('Incorrect!')
        print(f'{answers[index]} is the correct answer!')
    print('----------------------------------------------------------------------')
    print()


print(f'You got {score} out of {len(answers)}!')