def welcome_user():
    print("Welcome to AI Chatbot!")

    user_name = input("Please enter your name: ").strip()

    while user_name == "":
        print("Name cannot be empty. Please try again.")
        user_name = input("Please enter your name: ").strip()

    print(f"Hello {user_name}! How can I help you?")
    return user_name


def get_response(user_message, user_name):
    user_message = user_message.lower().strip()

    if user_message in [
        "hi",
        "hello",
        "hey",
        "hi there",
        "hello there",
        "hey buddy",
        "good morning",
        "good afternoon",
        "good evening",
    ]:
        return f"Hello, {user_name}! Nice to meet you."

    elif user_message in [
        "how are you",
        "how are you?",
        "how are you doing",
        "how are you doing?",
        "how are you today",
        "how are you today?",
    ]:
        return f"I am fine, {user_name}! Thank you for asking."
    elif user_message in [
        "what is your name",
        "what is your name?",
        "your name",
        "who are you",
        "who are you?",
        "tell me your name",
    ]:
        return "I am your Python chatbot, created using Python programming!"
    elif user_message in ["thank you", "thankyou", "thanks"]:
        return "You are welcome!"

    elif user_message in ["what can you do", "your features"]:
        return "I can greet you, answer simple questions, and chat with you!"

    elif user_message in ["help", "commands"]:
        return "You can ask me to greet you, tell you my name, or ask what I can do."

    elif user_message in ["who created you", "who made you"]:
        return "I was created using Python programming."

    else:
        return f"I'm sorry, {user_name}. I didn't quite understand that. Could you please rephrase your question?"


def main():
    user_name = welcome_user()

    while True:
        message = input("You: ")

        if message.strip() == "":
            print("Chatbot: Please enter a message.")
            continue

        if message.strip().lower() in ["exit", "bye", "goodbye", "good bye"]:
            print(f"Chatbot: Goodbye, {user_name}! Have a great day!")
            break

        response = get_response(message, user_name)
        print("Chatbot:", response)


if __name__ == "__main__":
    main()
