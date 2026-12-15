commands = {
	"pwd": "Print working directory",
	"ls": "List files and directories",
	"cd": "Change directory",
	"cat": "Display file contents",
	"find": "Search files and directories",
	"quit": "Exit the interactive shell",
	"grep": "Search text patterns in files",
	"wc": "Count lines, words and characters",
	"history": "Display command history",
	"mkdir": "Create directories",
	"touch": "Create empty files"
}

while True:

	command = input("Enter a Linux command (type 'help' for available commands, 'quit' to exit): ")

	if command == "quit":
		print("Goodbye !\n")
		break
	elif command == "help":
		print("Available commands:")
		for command_name in commands:
			print(f"{command_name}")
		print("\n")

	elif command in commands:
		print(commands[command])
		print("\n")
	else:
		print("I didn't understand your input.\n")
