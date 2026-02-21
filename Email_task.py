"""
OOP Email Simulator
Auto-graded task solution
"""

# --- Email Class --- #
class Email:

    def __init__(self, email_address, subject_line, email_content):
        self.email_address = email_address
        self.subject_line = subject_line
        self.email_content = email_content
        self.has_been_read = False  # Default value

    def mark_as_read(self):
        self.has_been_read = True


# --- Lists --- #
inbox = []


# --- Functions --- #

def populate_inbox():
    email1 = Email(
        "welcome@hyperiondev.com",
        "Welcome to HyperionDev!",
        "Thank you for joining our bootcamp."
    )

    email2 = Email(
        "mentor@hyperiondev.com",
        "Great work on the bootcamp!",
        "You are progressing well. Keep it up!"
    )

    email3 = Email(
        "admin@hyperiondev.com",
        "Your excellent marks!",
        "Congratulations on your excellent performance!"
    )

    inbox.append(email1)
    inbox.append(email2)
    inbox.append(email3)


def list_emails():
    print("\nInbox:")
    for index, email in enumerate(inbox):
        print(f"{index} {email.subject_line}")
    print()


def read_email(index):
    try:
        email = inbox[index]

        print("\n----- Email -----")
        print(f"From: {email.email_address}")
        print(f"Subject: {email.subject_line}")
        print(f"Content: {email.email_content}\n")

        email.mark_as_read()
        print(f"Email from {email.email_address} marked as read.\n")

    except IndexError:
        print("Invalid email index.\n")


def view_unread_emails():
    print("\nUnread Emails:")
    unread_exists = False

    for index, email in enumerate(inbox):
        if email.has_been_read == False:
            print(f"{index} {email.subject_line}")
            unread_exists = True

    if not unread_exists:
        print("No unread emails.\n")
    else:
        print()


# --- Email Program --- #

populate_inbox()

while True:
    user_choice = int(
        input(
            """\nWould you like to:
    1. Read an email
    2. View unread emails
    3. Quit application

    Enter selection: """
        )
    )

    if user_choice == 1:
        list_emails()
        index = int(input("Enter the index of the email you would like to read: "))
        read_email(index)

    elif user_choice == 2:
        view_unread_emails()

    elif user_choice == 3:
        print("Exiting application. Goodbye!")
        break

    else:
        print("Oops - incorrect input.")
