print("Welcome to the Quiz Game!")

playing = input("Do you want to play? ")

if playing != "Yes" and playing != "yes":
    print("Okay, maybe next time!")
    quit()
# elif playing == "Yes" and playing == "yes":
#     print("Great! Let's get started!")

print("--" * 15)
print("\n First question:")
answer_1 = input("\n What is the capital of France? ")

if answer_1 != "Paris" and answer_1 != "paris":
    print("\n Wrong answer! The correct answer is Paris.")
else:
    print("\n Correct! You got the first question right!")
    score = 1

print("--" * 15)
print("\n Second question:")
answer_2 = input("\n What is the largest planet in our solar system? ")

if answer_2 != "Jupiter" and answer_2 != "jupiter":
    print("\n Wrong answer! The correct answer is Jupiter.")
else:
    print("\n Correct! You got the second question right!")
    score += 1

print("--" * 15)
print("\n Third question:")
answer_3 = input("\n Who wrote the play 'Romeo and Juliet'? ")

if answer_3 != "William Shakespeare" and answer_3 != "william shakespeare":
    print("\n Wrong answer! The correct answer is William Shakespeare.")
else:
    print("\n Correct! You got the third question right!")
    score += 1

print("--" * 15)
print(f"\n Thanks for playing the Quiz Game! You scored {str(score)} out of 3.")
print("Goodbye!")