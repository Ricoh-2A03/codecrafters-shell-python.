import sys

def echo(args):
    """Echo command implementation"""
    if not args:
        print()
        return
    output = ' '.join(args)
    print(output)

def type_command(args):  # Changed name to avoid conflict with built-in type()
    """Type command implementation"""
    if not args:
        print("type: missing argument")
        return
    
    # args is a list, so get the first argument
    cmd_to_check = args[0]
    
    # Check if it's a known command
    if cmd_to_check == "echo":
        print(f"{cmd_to_check} is a shell builtin")
    elif cmd_to_check == "exit":
        print(f"{cmd_to_check} is a shell builtin")
    elif cmd_to_check == "type":
        print(f"{cmd_to_check} is a shell builtin")
    else:
        print(f"{cmd_to_check}: command not found")

def main():
    command = ''
    
    while command != "exit":
        sys.stdout.write("$ ")
        command = input()
        
        # Skip empty input
        if not command.strip():
            continue
        
        # Split command into parts
        parts = command.strip().split()
        cmd = parts[0]  # The command itself
        args = parts[1:]  # The arguments
        
        # Check for built-in commands
        if cmd == "echo":
            echo(args)
            
        elif cmd == "type":  # Changed to elif
            type_command(args)
            
        elif cmd == "exit":
            break  # Just break the loop, don't call exit()
            
        else:
            print(f"{cmd}: command not found")
        
if __name__ == "__main__":
    main()