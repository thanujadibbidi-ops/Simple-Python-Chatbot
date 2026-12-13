
def welcome_user():
    print("Welcome to AI Chatbot!")

    user_name = input("Please enter your name: ").strip()

    while user_name == "":
        print("Name cannot be empty. Please try again.")
        user_name = input("Please enter your name: ").strip()

    print(f"Hello {user_name}! How can I help you?")


welcome_user()

def get_response(user_message):
    user_message = user_message.lower().strip()

    if user_message in ["hi", "hello", "hey"] or user_message.startswith(("hi ", "hello ", "hey ")):
        return "Hello! Nice to meet you."

    elif user_message in ["how are you", "how are you doing"]:
        return "I am fine! Thank you for asking."

    elif user_message in ["what is your name", "your name"]:
        return "I am your Python chatbot."

    elif user_message in ["thank you", "thankyou", "thanks"]:
        return "You are welcome!"

    

    else:
        return "Sorry, I don't understand that message."


    

while True:
    message = input("You: ")

    if message.strip() == "":
        print("Chatbot: Please enter a message.")
        continue

    if message.strip().lower() in ["exit", "bye", "goodbye"]:
        print("Chatbot: Goodbye!")
        break

    response = get_response(message)
    print("Chatbot:", response)