# Function for chatbot replies
def chatbot_reply(user_input, user_name):

    user_input = user_input.lower()

    if user_input == "hello":
        return f"Hello {user_name}! 😊 Nice to meet you."

    elif user_input == "how are you":
        return "I'm fine, thanks! 😊 Hope you're doing well too."

    elif user_input == "your name":
        return "I am Likitha's Friendly Chatbot 🤖"

    elif user_input == "help":
        return (
            "You can type: hello, how are you, "
            "your name, motivate me, study tip, bye"
        )

    elif user_input == "motivate me":
        return "Believe in yourself 🌟 You can achieve great things!"

    elif user_input == "study tip":
        return "Study daily for small hours instead of last-minute preparation 📚"

    elif user_input == "bye":
        return f"Goodbye {user_name}! Have a wonderful day 👋"

    else:
        return "Sorry 😅 I don't understand that. Type 'help'."


# User name input
user_name = input("Enter your name: ")

print(f"\n🤖 Welcome {user_name} to Likitha's Friendly Chatbot!")
print("Type 'help' to know available commands.")
print("Type 'bye' to exit.\n")


# Chat loop
while True:

    user_input = input("You: ")

    response = chatbot_reply(user_input, user_name)

    print("Bot:", response)

    if user_input.lower() == "bye":
        break