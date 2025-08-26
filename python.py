def process_line(line):
    
    return line.upper()

def main():
    input_filename = input("Enter the name of the input file: ")

    try:
        with open(input_filename, 'r') as infile:
            lines = infile.readlines()
    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
        return
    except PermissionError:
        print(f"Error: Access denied  '{input_filename}'.")
        return
    except Exception as e:
        print(f"Error : {e}")
        return
    else:
        print(f"Successful {len(lines)} lines from '{input_filename}'.")
    output_filename = input_filename + ".modified"

    try:
        with open(output_filename, 'w') as outfile:
            for line in lines:
                modified = process_line(line)
                outfile.write(modified)
    except PermissionError:
        print(f"Error: Access denied when trying to write to '{output_filename}'.")
        return
    except IOError as e:
        print(f"An I/O error occurred while writing: {e}")
        return
    except Exception as e:
        print(f"An unexpected error occurred : {e}")
        return
    else:
        print(f"Successfully wrote modified content to '{output_filename}'.")
    finally:
        print("File processing operation completed.")

if __name__ == "__main__":
    main()
