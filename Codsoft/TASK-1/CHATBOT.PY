print("hii")
import random
import datetime

name = input("Enter your name: ")

responses = {
    "hello": ["Hello!", "Hi there!", "Welcome!"],
    "how are you": ["I'm doing great!", "I'm always ready to help."],
    "bye": ["Goodbye!", "See you soon!", "Have a nice day!"]
}

print(f"🤖 Hello {name}! Type 'exit' to quit.")

while True:
    user = input("You: ").lower()

    if user == "exit":
        print("Bot: Goodbye!")
        break

    elif "time" in user:
        print("Bot:", datetime.datetime.now().strftime("%I:%M %p"))

    elif "date" in user:
        print("Bot:", datetime.date.today())

    elif user.startswith("calculate"):
        try:
            expression = user.replace("calculate", "")
            print("Bot:", eval(expression))
        except:
            print("Bot: Invalid expression.")

    elif user in responses:
        print("Bot:", random.choice(responses[user]))

    else:
        print("Bot: Sorry, I don't understand.")