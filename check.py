import csv

def check_csv_quotes(file_path, output_cleaned=None):
    """
    Checks a CSV file for lines with unbalanced quotes.
    
    Args:
        file_path (str): Path to the CSV file.
        output_cleaned (str, optional): If provided, writes a cleaned CSV without bad rows.
    
    Returns:
        bad_rows (list of int): List of line numbers with unbalanced quotes.
    """
    bad_rows = []
    cleaned_lines = []

    with open(file_path, "r", encoding="utf-8") as f:
        for i, line in enumerate(f, start=1):
            # Count the number of quotes in the line
            quote_count = line.count('"')
            if quote_count % 2 != 0:
                # Odd number of quotes → unbalanced
                bad_rows.append(i)
                print(f"Line {i} has unbalanced quotes.")
            else:
                if output_cleaned:
                    cleaned_lines.append(line)

    if output_cleaned:
        with open(output_cleaned, "w", encoding="utf-8") as f:
            f.writelines(cleaned_lines)
        print(f"Cleaned CSV written to: {output_cleaned}")

    return bad_rows


# Example usage:
file_path = "imdb.csv"
bad_rows = check_csv_quotes(file_path, output_cleaned="cleaned_file.csv")

if not bad_rows:
    print("No unbalanced quote issues detected!")
else:
    print(f"Unbalanced quotes found in lines: {bad_rows}")
