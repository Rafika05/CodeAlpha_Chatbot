def chatbot():
    print("Chatbot: Hello! Type 'bye' to end the chat.")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in ["hello", "hi", "hey"]:
            print("Chatbot: Hi there!")
        
        elif user_input in ["how are you", "how are you doing"]:
            print("Chatbot: I'm doing great, thanks for asking!")
        
        elif user_input in ["what is your name", "who are you"]:
            print("Chatbot: I'm your AI friend.")
        
        
        elif user_input in ["bye", "goodbye", "see you"]:
            print("Chatbot: Goodbye! Have a wonderful day!")
            break
        
        else:
            print("Chatbot: Sorry, I don't understand that.")

chatbot()
