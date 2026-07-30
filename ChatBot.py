def reply(msg):
    if msg == "hello":
        print("Hi! Nice to meet you.")
    elif msg == "hi":
        print("Hello! How can I help you?")
    elif msg == "hey":
        print("Hey! Welcome.")
    elif msg == "how are you":
        print("I'm fine, thanks! How are you?")
    elif msg == "your name":
        print("My name is SimpleBot.")
    elif msg == "who are you":
        print("I am a basic rule-based chatbot.")
    elif msg == "what can you do":
        print("I can answer some basic questions.")
    elif msg == "help":
        print("You can ask me about my name, time, date, creator or say hello.")
    elif msg == "time":
        print("Sorry, I cannot tell the real time.")
    elif msg == "date":
        print("Sorry, I cannot tell today's date.")
    elif msg == "creator":
        print("I was created using Python.")
    elif msg == "thanks":
        print("You're welcome!")
    elif msg == "thank you":
        print("Glad to help!")
    elif msg == "good morning":
        print("Good Morning! Have a great day.")
    elif msg == "good afternoon":
        print("Good Afternoon!")
    elif msg == "good evening":
        print("Good Evening!")
    elif msg == "good night":
        print("Good Night! Sweet dreams.")
    elif msg == "bye":
        print("Goodbye! Have a nice day.")
    else:
        print("Sorry, I don't understand.")


def start():
    print("===== Simple Chatbot =====")
    print("Type 'bye' to exit.")

    while True:
        text = input("You: ").lower()

        reply(text)

        if text == "bye":
            break


start()