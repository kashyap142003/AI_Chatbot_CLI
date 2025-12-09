from chatbot import Chatbot

bot = Chatbot()

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit", "stop"]:
        print("Goodbye!")
        break

    response = bot.ask(user_input)

    print("AI: ", response, "\n")