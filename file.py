def main():
    # Ask the user for the filename to read
    input_filename = input("Enter the filename to read: ")
    
    try:
        # Open and read the content of the file
        with open(input_filename, 'r') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
        return
    except IOError:
        print(f"Error: The file '{input_filename}' cannot be read.")
        return
    
    # Modify the content (convert to uppercase)
    modified_content = content.upper()
    
    # Define the output filename
    output_filename = "modified_" + input_filename
    
    try:
        # Write the modified content to the new file
        with open(output_filename, 'w') as file:
            file.write(modified_content)
        print(f"Modified content written to '{output_filename}'.")
    except IOError:
        print(f"Error: Could not write to the file '{output_filename}'.")

if __name__ == "__main__":
    main()

