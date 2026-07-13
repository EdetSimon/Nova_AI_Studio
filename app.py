from chatbot import NovaChatbot
from commands import CommandHandler

nova = NovaChatbot()

command_handler = CommandHandler(nova)

print("=" * 45)
print("        NOVA AI STUDIO v1.0")
print("=" * 45)
print("Welcome, Alphaa! 👋")
print("Type /help to see available commands.")
print("Type exit to quit.")
print("=" * 45)
print()

while True:

    user_input = input("You: ")

    print("\nNova is thinking...\n")

    if user_input.lower() == "exit":
        print("Goodbye Alphaa!")
        break

    if command_handler.execute(user_input.lower()):
        continue


    nova.add_user_message(user_input)

    reply = nova.generate_response()

    print("\nNova:", reply)