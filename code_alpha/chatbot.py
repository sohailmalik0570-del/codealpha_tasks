RESPONSES = {
    "hello": "Hi there! How can I help you today?",
    "hi": "Hello! Ask me anything about Python or this project.",
    "how are you": (
        "I'm doing great, thanks for asking! How are you getting on with your"
        " code?"
    ),
    "help": (
        "You can greet me, ask what I can do, ask about Python, or type 'bye'"
        " to quit."
    ),
    "python": (
        "Python is a readable, versatile language great for scripting, data"
        " work, and backend apps."
    ),
}


def get_reply(user_message):
  cleaned = user_message.strip().lower()
  if not cleaned:
    return "Say something so we can chat!"

  for keyword, reply in RESPONSES.items():
    if keyword in cleaned:
      return reply

  return (
      "I'm not sure how to answer that yet. Try asking for 'help' or saying"
      " 'hello'."
  )


def run_chatbot():
  print("=== Basic Chatbot (type 'bye' to exit) ===")
  while True:
    user_input = input("You: ").strip()
    if user_input.lower() in {"bye", "exit", "quit"}:
      print("Bot: Goodbye! Good luck with your submission.")
      break

    print(f"Bot: {get_reply(user_input)}")


if __name__ == "__main__":
  run_chatbot()
