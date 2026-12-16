name = input("Enter your name: ")
command_count = 0
command_history = []
response_history = []

commands = ["hello", "about", "python", "ai", "help", "exit"]
print("========================= Welcome to the Python AI Chatbot ==============================")
print(f"Hello {name}! Welcome to the Python AI Chatbot.")
#Displaying available commands using range()
print("\n========== AVAILABLE COMMANDS ==========")
for i in range(len(commands)):
    print(f"{i+1}. {commands[i]}")

while True:
    command = input("\nEnter a command (type 'help' for options): ").lower()
    
    if not command:
        print("Chatbot: Empty input detected. Please enter a command.")
        continue
    else:
        command_count += 1
        command_history.append(command)
        if command == "hello":
            response = f"Hello {name}! How can I help you today?"
            print(f"Chatbot: {response}")
        elif command == "about":
            response = "I am a simple rule-based chatbot developed using Python."
            print(f"Chatbot: {response}")
        elif command == "python":
            response = "Python is a high-level, interpreted programming language known for its simplicity and readability."
            print(f"Chatbot: {response}")
        elif command == "ai":
            response = "Artificial Intelligence (AI) is the simulation of human intelligence in machines that are programmed to think and learn like humans."
            print(f"Chatbot: {response}")
        elif command == "help":
            response = "Available commands: hello, about, python, ai, help, exit"
            print(f"Chatbot: {response}")
        elif command == "exit":
            response = "Thank you for chatting. Goodbye!"
            print(f"Chatbot: {response}")
            break
        else:
            response = "Sorry, I didn't understand that. Type 'help' to see the list of available commands."
            print(f"Chatbot: {response}")

        response_history.append(response)

print("\n===== CONVERSATION SUMMARY =====\n")
print(f"User: {name}")
print(f"Total commands entered:{command_count}")
if command_history:
    print("\n========== Command History ==========")
    for index, command in enumerate(command_history, start=1):
            print(f"{index}. {command}")

    print("\n========== CONVERSATION DETAILS ==========")        
    for command, response in zip(command_history, response_history):
        print(f"\nUser: {command}")
        print(f"Chatbot: {response}")

else:
    print("No commands were entered during this session.")        

if False:
    pass  # Placeholder for any additional code that might be added later

print("\nChatbot session completed.")