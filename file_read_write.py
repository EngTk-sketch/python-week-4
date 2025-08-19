def main():
    print("File Read & Write Program")
    
    # Ask the user for the input filename
    input_file = input("Enter the filename to read: ")
    
    try:
        # Open and read the input file
        with open(input_file, "r") as infile:
            content = infile.read()
        
        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()
        
        # Ask the user for the output filename
        output_file = input("Enter the filename to save modified content: ")
        
        # Write the modified content to the output file
        with open(output_file, "w") as outfile:
            outfile.write(modified_content)
        
        print(f"Success! Modified content written to '{output_file}'.")
    
    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
    except IOError:
        print(f"Error: Could not read or write files. Check permissions.")

if __name__ == "__main__":
    main()
