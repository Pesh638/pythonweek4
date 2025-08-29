def modify_content(content):
    """
    Function to modify file content.
    For demo purposes, we’ll convert text to uppercase.
    You can change this logic as needed.
    """
    return content.upper()


def main():
    # Ask user for filename
    filename = input("Enter the name of the file to read: ")

    try:
        # Try opening the file
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify the content
        modified_content = modify_content(content)

        # Write to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"File has been successfully modified and saved as '{new_filename}'.")

    except FileNotFoundError:
        print(f"Error ❌: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"Error ❌: You don’t have permission to read '{filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
