print("hello i am an AI bot. what is your name? : ")
name= input()
print(f"nice to meet you, {name}!")
print("How are you feeling today? (good/bad/maybe/im not telling/ok/ none of ur business) : ")
mood=input().lower()
print("How are you feeling today? (good/bad) : ")
mood = input().lower()

if mood == "good":
    print("I'm glad to hear that!")
elif mood == "bad":
    print("I'm sorry to hear that. Hope things get better soon.")
else:
    print("I see. Sometimes it's hard to put feelings into words.")

print(f"It was nice chatting with you {name}. Goodbye!")