import random
import string
import textwrap
from colorama import Fore, Style, init
import sys

init(autoreset=True)  # colorama auto reset

def encode_secret_code(text):
    try:
        a = text.split()
        for i in range(len(a)):
            prifix = ''.join(random.choices(string.ascii_lowercase, k=3))
            sufix = ''.join(random.choices(string.ascii_lowercase, k=3))

            if len(a) >= 3:
                first = a[i][0]
                rest = a[i][1:]
                a[i] = prifix + rest + first + sufix
            else:
                first = a[i][0]
                rest = a[i][1:]
                a[i] = rest + first
        return ' '.join(a)
    except Exception as e:
        print(Fore.RED + f"[Error in Encoding] {e}")
        return ""

def decoder(msg):
    try:
        b = msg.split()
        for i in range(len(b)):
            r = b[i]
            if len(r) >= 7:
                s = r[3:-3]
                if s:
                    f = s[-1] + s[:-1]
                    b[i] = f
                else:
                    b[i] = ''
            else:
                f = r[-1] + r[:-1]
                b[i] = f
        return " ".join(b)
    except Exception as e:
        print(Fore.RED + f"[Error in Decoding] {e}")
        return ""

def colorize(text, color):
    colors = {
        "GREEN": "\033[32m",
        "MAGENTA_BOLD": "\033[1;35m",
        "YELLOW": "\033[33m",
        "BLUE": "\033[34m",
        "CYAN_BOLD": "\033[1;36m",
        "YELLOW_BOLD": "\033[1;33m",
        "GREEN_BOLD": "\033[1;32m",
        "RED": "\033[31m",
        "RESET": "\033[0m"
    }
    return f"{colors.get(color, '')}{text}{colors['RESET']}"

def main():
    print(colorize("\n···············································································", "GREEN"))
    print(colorize(":.###....###...######.............######....#######..#########...########..########............................:", "BLUE"))
    print(colorize(":.####..####..##....##...........##....##..##.....##..##.....##..##........##.....##.........................:", "BLUE"))
    print(colorize(":.##..##..##..##.................##........##.....##..##.....##..##........##.....##...........................:", "BLUE"))
    print(colorize(":.##..#...##...######............##........##.....##..##.....##..#####.....##.####.............................:", "BLUE"))
    print(colorize(":.##......##........##...........##........##.....##..##.....##..##........##....##...............................:", "BLUE"))
    print(colorize(":.##......##..##....##...........##....##..##.....##..##.....##..##........##.....##..............................:", "BLUE"))
    print(colorize(":.##......##...######.............######....#######..#########...########..##.....##..........................:", "BLUE"))
    print(colorize("···········································································...............······", "GREEN"))

def show_warning_and_wait(warning_text):
    """Print the warning banner in RED and wait for user input."""
    try:
        lines = textwrap.dedent(warning_text).strip().splitlines()
        width = max(len(line) for line in lines) + 4
        print("\n" + Fore.RED + "=" * width)
        for line in lines:
            print(Fore.RED + "| " + line.ljust(width - 4) + " |")
        print(Fore.RED + "=" * width + "\n" + Style.RESET_ALL)

        status = input(Fore.YELLOW + "⚠ Press Enter to continue (or type Exit to cancel)...\n" + Style.RESET_ALL).lower()
        if status == "exit":
            print(Fore.GREEN + "\nProgram exited by user.")
            sys.exit(0)
        print(colorize("You pressed Enter, program continued...", "GREEN"))
    except Exception as e:
        print(Fore.RED + f"[Error in Warning Screen] {e}")
        sys.exit(1)

WARNING = """
    ⚠️  WARNING - READ CAREFULLY ⚠️

    This program is designed for **secret message encoding and decoding** 
    using a simple random-prefix/suffix + letter-shift logic.

    ✦ It is intended for **fun and educational purposes only**.
    ✦ Do NOT use this program for sensitive or highly confidential data.
    ✦ Encoded messages are NOT secure against advanced analysis.
    ✦ Always remember: "Same method can both encode and decode."

    ➤ Available Features:
        1. Encode → Hide your text into a coded message
        2. Decode → Reveal the hidden text back
        3. Exit   → Quit the program safely

    Use at your own responsibility.
"""

if __name__ == "__main__":
    main()
    show_warning_and_wait(WARNING)
    while True:
        try:
            print(Fore.GREEN + "You can choose one from below:-")
            print(Fore.BLUE + "1. Encode \n2. Decode\n3. Exit")

            choice = input("Enter your choice: ").strip()
            if not choice.isdigit():
                print(Fore.RED + "❌ Invalid input! Please enter a number (1-3).")
                continue

            choice = int(choice)

            if choice == 1:
                user_input = input("Enter your message: ").strip()
                if not user_input:
                    print(Fore.RED + "❌ Empty input! Please enter some text.")
                    continue
                encoded = encode_secret_code(user_input)
                print(Fore.CYAN + "Your Secret Message is:", Fore.MAGENTA+encoded)

            elif choice == 2:
                user_code = input("Enter your secret code here: ").strip()
                if not user_code:
                    print(Fore.RED + "❌ Empty input! Please enter a code.")
                    continue
                decoded = decoder(user_code)
                print(Fore.YELLOW + "Your Decoded Message is:", Fore.MAGENTA+decoded)

            elif choice == 3:
                print(Fore.GREEN + "✅ Thanks for using our Program...")
                break

            else:
                print(Fore.RED + "❌ Invalid choice! Please select 1, 2, or 3.")

        except KeyboardInterrupt:
            print(Fore.YELLOW + "\n⚠ Program interrupted by user. Exiting safely...")
            break
        except Exception as e:
            print(Fore.RED + f"⚠ Unexpected error occurred: {e}")

