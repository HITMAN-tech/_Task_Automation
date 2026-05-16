import re
from pathlib import Path


EMAIL_PATTERN = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"


def extract_emails(input_file, output_file):
    input_path = Path(input_file)
    output_path = Path(output_file)

    if not input_path.exists():
        print("Input file not found:", input_file)
        return

    text = input_path.read_text(encoding="utf-8")
    emails = re.findall(EMAIL_PATTERN, text)
    unique_emails = sorted(set(emails))

    output_path.write_text("\n".join(unique_emails), encoding="utf-8")

    print("Email extraction completed.")
    print("Total emails found:", len(unique_emails))
    print("Saved to:", output_file)


def main():
    print("Email Extractor Automation")
    print("This program extracts emails from a text file.\n")

    input_file = input("Enter input text file name: ").strip()
    output_file = input("Enter output file name: ").strip()

    if not output_file:
        output_file = "extracted_emails.txt"

    extract_emails(input_file, output_file)


if __name__ == "__main__":
    main()

