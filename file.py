def main():
    # Ask the user for the input filename
    input_filename = input("Enter the filename to read: ")

    try:
        # Try to open and read the file
        with open(input_filename, "r") as infile:
            content = infile.read()

        # Modify the content (example: make all text uppercase)
        modified_content = content.upper()

        # Ask user for output filename
        output_filename = input("Enter the filename to write the modified version: ")

        # Write the modified content to the new file
        with open(output_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"Modified file written successfully to '{output_filename}'")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
    except IOError:
        print(f"Error: The file '{input_filename}' cannot be read.")

if __name__ == "__main__":
    main()
