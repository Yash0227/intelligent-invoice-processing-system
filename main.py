import os
from src.invoice_processor import process_invoice

def main():
    print("\n=== Intelligent Invoice Processing System ===\n")
    file_path = input("Enter invoice file path (PDF or DOCX): ").strip()

    if not os.path.exists(file_path):
        print("❌ File not found.")
        return

    result = process_invoice(file_path)

    print("\n=== FINAL RESULT ===")
    for key, value in result.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()
