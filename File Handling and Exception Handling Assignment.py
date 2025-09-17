def modify_file(input_file, output_file):
    """Reads content from input_file, modifies it, and writes to output_file."""
    try:
        with open(input_file, "r") as infile:
            content = infile.read()

        # Example modification: convert text to uppercase
        modified_content = content.upper()

        with open(output_file, "w") as outfile:
            outfile.write(modified_content)

        print(f"Modified content written to {output_file}")

    except FileNotFoundError:
        print("Error: Input file not found.")
    except PermissionError:
        print("Permission denied when accessing the file.")
    except Exception as e:
        print(f"Unexpected error: {e}")


def main():
    print("=== File Read & Write with Error Handling ===")

    # Ask user for input file
    input_file = input("Enter the input filename: ")
    output_file = "output.txt"  # always write modified content to output.txt

    try:
        # Try reading the file content first
        with open(input_file, "r") as f:
            print("Original file content:")
            print(f.read())

        # Call modify_file function
        modify_file(input_file, output_file)

    except FileNotFoundError:
        print("That file does not exist. Please check the filename.")
    except PermissionError:
        print("You don’t have permission to read this file.")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
