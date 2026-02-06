def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    # Exit first
    if any(word in user_input for word in ["bye", "exit", "quit"]):
        return "👋 Goodbye! Best wishes for your internship journey 🌟"

    # Internship related
    elif "internship" in user_input:
        return (
            "📌 An internship helps you gain real-world experience, "
            "improve skills, and understand industry work culture."
        )

    # Skills
    elif "skills" in user_input:
        return (
            "🛠️ Important skills include:\n"
            "• Communication 💬\n"
            "• Problem-solving 🧠\n"
            "• Technical basics 💻\n"
            "• Teamwork 🤝"
        )

    # AI
    elif "artificial intelligence" in user_input or user_input == "ai":
        return (
            "🤖 Artificial Intelligence enables machines to think, "
            "learn, and make decisions like humans."
        )

    # Motivation
    elif any(word in user_input for word in ["demotivated", "sad", "tired", "lost"]):
        return (
            "🌱 It's okay to feel this way sometimes.\n"
            "Take small steps every day — consistency beats perfection 💪"
        )

    # Help
    elif "help" in user_input:
        return (
            "ℹ️ I can help you with:\n"
            "• Internship information\n"
            "• Required skills\n"
            "• AI basics\n"
            "• Motivation"
        )

    # Greetings (placed AFTER other rules)
    elif user_input in ["hi", "hello", "hey"]:
        return "Hello! 👋 I'm your Internship Guidance Bot 🤖. How can I help you?"

    # Thanks
    elif "thank" in user_input:
        return "You're welcome! 😊 Happy to help 🚀"

    else:
        return "❓ I didn't understand that. Please try again or type 'help'."



# Chat loop
print("===================================")
print(" 🤖 Internship Guidance Chatbot ")
print(" Type 'help' to see what I can do ")
print(" Type 'bye' to exit ")
print("===================================")

while True:
    user = input("\nYou: ")
    reply = chatbot_response(user)
    print("Bot:", reply)

    if any(word in user.lower() for word in ["bye", "exit", "quit"]):
        break
