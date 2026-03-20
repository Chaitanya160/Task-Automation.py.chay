Task Automation Script
This project is a Python script designed to automate a common repetitive task: extracting email addresses from a text file.
Features
Reads input from a specified text file.
Uses regular expressions (regex) to extract valid email addresses.
Removes duplicate email addresses.
Saves the results to a separate output file (e.g., emails.txt).
How to Use
Create a text file (e.g., input.txt) with some content, ensuring it contains lines with potential email addresses.
Run the script in your terminal or command line.
Check the output file (e.g., emails.txt) for extracted email addresses.
Technologies Used
Python
Regular Expressions (re module)
File Input/Output
How It Works
The script opens a specified input file, reads its content, and applies a regex pattern to extract all valid email addresses. It then removes duplicates and saves the results to a new file.
Contribution
Feel free to fork this repo or submit pull requests for improvements.
