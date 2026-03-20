# Task Automation Project
# Email Extractor Script

import re

INPUT_FILE = "input.txt"
OUTPUT_FILE = "emails.txt"

def extract_emails(text):
    # Regex pattern for emails
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+'
    return re.findall(email_pattern, text)

def main():
    try:
        # Read input file
        with open(INPUT_FILE, "r") as file:
            content = file.read()

        # Extract emails
        emails = extract_emails(content)

        # Remove duplicates
        emails = list(set(emails))

        # Save to output file
        with open(OUTPUT_FILE, "w") as file:
            for email in emails:
                file.write(email + "\n")

        print(" Emails extracted successfully!")
        print(f" Saved in {OUTPUT_FILE}")
        print(f" Total Emails Found: {len(emails)}")

    except FileNotFoundError:
        print("❌ input.txt file not found. Please create it first.")

if __name__ == "__main__":
    main()