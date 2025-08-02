def chatbot(user_input):
    # Convert input to lowercase to handle case-insensitive matching
    user_input = user_input.lower()

    # Predefined responses
    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I didn't understand that." 


def run_chatbot():
    print("Chatbot: Hello! Type 'bye' to exit.")  

    while True:
        user_input = input("You: ")
        response = chatbot(user_input)
        print("Chatbot:", response)
        
        if user_input.lower() == "bye":
            break


# Run the chatbot
run_chatbot()
