import sys


def main():
    
    command = ''

    while command != "exit":
        sys.stdout.write("$ ")
        command = input()
        if command != "exit":
            print(f"{command}: command not found")

if __name__ == "__main__":
    main()
