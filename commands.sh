#!/bin/bash

# This script generates commands to run the activity generator for each project.
# It assumes a directory structure like: class_folder/project_folder/conteudo.md

# Set the base directory for the search. Assuming the current directory is the root of "class" folders.
BASE_DIR="/mnt/c/Users/saoflfer/Documents/PROJETOS/PNAAT/26.03.25 - Atividades para o presencial/conteudo"

# Path to the main script
MAIN_SCRIPT="src/atividade_generators/main.py"

# Path to the question template file
QUESTION_TEMPLATE_FILE="./test_folder/template_quiz.md"

# Find all 'conteudo.md' files within the BASE_DIR
find "$BASE_DIR" -name "conteudo.md" | while read -r project_content_file; do
  # Get the directory of the conteudo.md file
  project_dir=$(dirname "$project_content_file")

  # Construct the output file path in the same directory
  output_file="${project_dir}/output.md"

  # Generate the command
  # Escape spaces in paths for the generated command
  project_content_file_escaped=$(echo "$project_content_file" | sed 's/ /\\ /g')
  output_file_escaped=$(echo "$output_file" | sed 's/ /\\ /g')
  echo "uv run python $MAIN_SCRIPT --project_content_file \"$project_content_file_escaped\" --output_file \"$output_file_escaped\" --question_template_file \"$QUESTION_TEMPLATE_FILE\""
done > generated_commands.txt