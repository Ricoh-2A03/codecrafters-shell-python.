import sys


def main():
    
    command = ''

    while command != "exit":
        sys.stdout.write("$ ")
        command = input()
        print(f"[debug] raw input: {repr(command)}")
        if command != "exit":
            print(f"{command}: command not found")

if __name__ == "__main__":
    main()
