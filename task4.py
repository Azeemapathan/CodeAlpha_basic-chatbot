print("🤖 Chatbot: Hello! Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if user_input == "hi" or user_input == "hello":
        print("🤖 Chatbot: Hello! How can I help you?")

    elif "how are you" in user_input:
        print("🤖 Chatbot: I'm doing great! 😊 What about you?")

    elif "your name" in user_input:
        print("🤖 Chatbot: I am a simple rule-based chatbot.")

    elif "help" in user_input:
        print("🤖 Chatbot: I can answer simple questions like greetings, name, and time.")

    elif "time" in user_input:
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M:%S")
        print("🤖 Chatbot: Current time is", current_time)

    elif user_input == "bye":
        print("🤖 Chatbot: Goodbye! Have a nice day 👋")
        break

    else:
        print("🤖 Chatbot: Sorry, I don't understand that.")
