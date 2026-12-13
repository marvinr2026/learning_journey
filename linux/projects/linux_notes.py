commands = {
	"pwd": "Print working directory",
	"ls": "List files and directories",
	"cd": "Change directory",
	"cat": "Display file contents",
	"find": "Search files and directories"
}

command = input("Enter a Linux command: ")

if command in commands:
	print(commands[command])
else:
	print("Command not found")
