# Combined File Read, Write, and Error Handling Program

filename = input("Enter the filename to read: ")

try:
    # Try reading the file
    with open(filename, "r") as infile:
        content = infile.read()
        print("\n📖 Original content:\n")
        print(content)

    # Modify content (convert to uppercase)
    modified_content = content.upper()

    # Create a new file and write modified content
    new_filename = "modified_" + filename
    with open(new_filename, "w") as outfile:
        outfile.write(modified_content)

    print(f"\n✅ Modified file saved as '{new_filename}'")

except FileNotFoundError:
    print("❌ Error: The file does not exist.")
except PermissionError:
    print("❌ Error: You don't have permission to read this file.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
