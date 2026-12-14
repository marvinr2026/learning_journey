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
	print("Available commands:")

	for command_name in commands:
		print(f"{command_name}")
