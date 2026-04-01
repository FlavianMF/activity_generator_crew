#!/bin/bash

# Check if correct number of arguments are provided
if [ "$#" -ne 2 ]; then
    echo "Usage: $0 <root_folder> <output_file>"
    exit 1
fi

ROOT_FOLDER="$1"
OUTPUT_FILE="$2"

# Clear the output file if it exists, or create it
> "$OUTPUT_FILE"

echo "Searching for output.md files in '$ROOT_FOLDER' and consolidating into '$OUTPUT_FILE'..."

# Find all output.md files recursively
find "$ROOT_FOLDER" -type f -name "output.md" | while read -r filepath; do
    # Get the directory name (parent folder of output.md)
    dir_name=$(basename "$(dirname "$filepath")")

    echo "--- Folder: $dir_name ---" >> "$OUTPUT_FILE"
    echo "" >> "$OUTPUT_FILE"
    cat "$filepath" >> "$OUTPUT_FILE"
    echo "" >> "$OUTPUT_FILE"
    echo "" >> "$OUTPUT_FILE" # Add an extra newline for better separation
done

echo "Consolidation complete. Output written to '$OUTPUT_FILE'."
