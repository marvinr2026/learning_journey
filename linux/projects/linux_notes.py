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

	command = input("Enter a Linux command: ")

	if command == "quit":
		print("Goodbye !")
		break

	if command in commands:
		print(commands[command])
	else:
		print("Available commands:")

		for command_name in commands:
			print(f"{command_name}")
