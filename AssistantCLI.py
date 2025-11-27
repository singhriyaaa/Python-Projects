import webbrowser
import datetime
import os


def open_google():
    print("Opening Google...")
    webbrowser.open("https://www.google.com")


def play_song():
    print("Playing a song on YouTube...")
    webbrowser.open(
        "https://www.youtube.com/results?search_query=latest+songs")


def tell_time():
    now = datetime.datetime.now().strftime("%I:%M %p")
    print(f"The current time is {now}")


def main():
    print("🔹 Welcome to your Personal Assistant!")
    print("Commands: open google | play song | tell time | exit")
    print("-----------------------------------------------------")

    while True:
        command = input("Enter your command: ").lower()

        if "open google" in command:
            open_google()

        elif "play song" in command:
            play_song()

        elif "tell time" in command:
            tell_time()

        elif "exit" in command:
            print("Goodbye! 👋")
            break

        else:
            print("❌ Sorry, I didn’t understand. Try again!")


if __name__ == "__main__":
    main()
