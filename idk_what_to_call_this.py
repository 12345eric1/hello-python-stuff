print("idk")
print("type bye to leave")
while True:
    msg = input("You: ")
    low = msg.lower()
    if msg == "":
        print("Bot: empty...")
    elif low == "bye" or low == "quit" or low == "exit":
        print("Bot: bye")
        break
    elif "hello" in low or "hi" in low or "hey" in low:
        print("Bot: hello!")
        if "there" in low:
            print("Bot: general kenobi")
    elif "how are you" in low:
        print("Bot: i am a stack of ifs")
    elif "your name" in low or "who are you" in low:
        print("Bot: IF-BOT")
    elif "weather" in low:
        print("Bot: i only know if statements")
    elif "joke" in low:
        print("Bot: why did the if cross the road? else.")
    elif "help" in low:
        print("Bot: ask me stuff. i might have an if for it.")
    elif "math" in low or "calculate" in low:
        print("Bot: i can't do math, but i can compare strings")
    elif "python" in low:
        print("Bot: python is cool")
        if "love" in low:
            print("Bot: me too")
    elif "food" in low or "hungry" in low:
        print("Bot: eat something")
    elif "time" in low:
        print("Bot: it's if o'clock")
    elif "love" in low:
        print("Bot: love is an if with no else")
    elif "sad" in low or "bad" in low:
        print("Bot: sorry")
    elif "good" in low or "great" in low:
        print("Bot: nice")
    elif "ai" in low or "robot" in low:
        print("Bot: i am ai made of ifs")
    elif "if" in low:
        print("Bot: yes, if")
    elif "else" in low:
        print("Bot: else is my cousin")
    elif "loop" in low:
        print("Bot: while True: chat")
    elif "code" in low:
        print("Bot: code code code")
    elif "game" in low:
        print("Bot: i only play if/else")
    elif "dog" in low or "cat" in low:
        print("Bot: animal detected")
    elif "music" in low:
        print("Bot: beep boop")
    elif "sleep" in low:
        print("Bot: zzz")
    elif "yes" in low:
        print("Bot: yes")
    elif "no" in low:
        print("Bot: no")
    elif "?" in msg:
        print("Bot: question mark detected")
        if "why" in low:
            print("Bot: because")
        elif "what" in low:
            print("Bot: what what")
        else:
            print("Bot: idk")
    elif "!" in msg:
        print("Bot: calm down")
    else:
        print("Bot: i have no if for that")
        if len(msg) > 20:
            print("Bot: that was long")
        else:
            print("Bot: short one")
