def chatbot():
    print("Bot: Hello! I am your assistant.")
    print("Bot: Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hello":
            print("Bot: Hi there!")
        
        elif user_input == "hi":
            print("Bot: Hello! How can I help you?")
        
        elif "how are you" in user_input:
            print("Bot: I'm just a bot, but I'm doing great!")
        
        elif "your name" in user_input:
            print("Bot: I am RuleBot, your simple chatbot.")
        
        elif "who created you" in user_input:
            print("Bot: I was created using Python.")
        
        elif "time" in user_input:
            import datetime
            now = datetime.datetime.now()
            print("Bot: Current time is", now.strftime("%H:%M:%S"))
        
        elif "date" in user_input:
            import datetime
            today = datetime.date.today()
            print("Bot: Today's date is", today)
        
        elif "price" in user_input:
            print("Bot: Our product costs $10.")
        
        elif "hours" in user_input:
            print("Bot: We are open from 9 AM to 5 PM.")
        
        elif "location" in user_input:
            print("Bot: We are located in New York.")
        
        elif "thanks" in user_input or "thank you" in user_input:
            print("Bot: You're welcome!")
        
        elif "help" in user_input:
            print("Bot: I can answer questions about price, time, date, and location.")
        
        elif "weather" in user_input:
            print("Bot: I can't check live weather yet, but it's always sunny in code!")
        
        elif "joke" in user_input:
            print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")
        
        elif user_input == "bye":
            print("Bot: Goodbye! Have a nice day!")
            break
        
        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()
