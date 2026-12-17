commands = {
	"pwd": {
        "description": "Print working directory",
        "example": "pwd",
        },
	"ls": {
        "description": "List files and directories",
        "example": "ls -R",
        },
	"cd": {
        "description": "Change directory",
        "example": "cd /var/log",
        },
	"cat": {
        "description": "Display file contents",
        "example": "cat /var/log",
        },
	"find": {
        "description": "Search files and directories",
        "example": "find . -name '*.py'",
        },
	"grep": {
        "description": "Search text patterns in files",
        "example": "grep -i 'error' app.log",
        },
	"wc": {
        "description": "Count lines, words and characters",
        "example": "wc -l note.txt",
        },
	"history": {
        "description": "Display command history",
        "example": "history | tail -n 10",
        },
	"mkdir": {
        "description": "Create directories",
        "example": "mkdir -p project/python",
        },
	"touch": {
        "description": "Create empty files",
        "example": "touch todo.txt",
        },
}

while True:
	command = input("Enter a Linux command (type 'help' for available commands, 'quit' to exit): ").lower().strip()

	if command == "quit":
		print("Goodbye !\n")
		break
	elif command == "help":
		print("Available commands:")
		
		for command_name in commands:
                        print(f"- {command_name} : {commands[command_name]['description']}")
		
        elif command in commands:
                print(f"Description: {commands[command]['description']}")
                print(f"Example: {commands[command]['example']}")

        else:
		print("I didn't understand your input.\n")
