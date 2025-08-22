#function to midify the  content.
def modify_file_content(content):
    # Example modification: reverse each line and convert to uppercase
    lines = content.splitlines()
    modified_lines = [line.upper() for line in lines]
    return "\n".join(modified_lines)

try:
    # 🧪 Ask user for filename
    filename = input("Enter the name of the file to read (e.g., input.txt): ")

    # 🖋️ Read the file
    with open(filename, "r") as file:
        original_content = file.read()

    # Modify the content
    modified_content = modify_file_content(original_content)

    # Write to a new file
    with open("modified_output.txt", "w") as output_file:
        output_file.write(modified_content)

    print("✅ Success! Modified content has been written to 'modified_output.txt'.")

except FileNotFoundError:
    print("❌ Error: The file does not exist. Please check the filename and try again.")
except IOError:
    print("⚠️ Error: The file could not be read. Make sure you have permission to access it.")
