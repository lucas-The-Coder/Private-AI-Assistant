import os
from assistant import get_key, encrypt_text, ask_question


def main():
    key = get_key()

    # Display the menu
    print("=== Private AI Document Assistant ===")
    print("1. Add a new document")
    print("2. Ask a question")
    print("3. Quit")

    while True:
        choice = input("\nChoose: ").strip()

        if choice == "1":
            filename = input("Enter a filename (e.g., notes.enc): ").strip()
            if not filename:
                print("Filename cannot be empty.")
                continue

            text = input("Paste your document text: ")
            encrypted_data = encrypt_text(text, key)

            with open(filename, "wb") as file:
                file.write(encrypted_data)

            print("Document saved and encrypted")

        elif choice == "2":
            filename = input("Which file? ").strip()

            if not os.path.exists(filename):
                print(f"Error: '{filename}' does not exist.")
                continue

            question = input("Your question: ").strip()
            answer = ask_question(question, filename, key)
            print(f"\nAnswer: {answer}")

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
