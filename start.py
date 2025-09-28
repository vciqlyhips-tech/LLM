import pyperclip

def main():
    print("Simple Copy-Paste Tool")
    text = input("Enter the text you want to copy: ")
    pyperclip.copy(text)
    print("Text copied to clipboard!")
    print("You can now paste it anywhere (Ctrl+V)")

if __name__ == "__main__":
    main()