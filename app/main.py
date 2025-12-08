import sys

def echo(args):
    if not args:
        print()
        return
    output = ' '.join(args)
    print(output)

        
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
        elif cmd == "exit":
            continue  # Will exit on next loop check
        else:
            print(f"{cmd}: command not found")

if __name__ == "__main__":
    main()