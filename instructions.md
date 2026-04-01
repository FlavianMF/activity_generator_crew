# How to Use the Activity Generator Crew

This document provides instructions on how to use the CrewAI application to generate class activities based on technical project content.

## Overview

The application takes a technical project description, identifies pedagogical objectives, selects suitable activity types, and then generates 5 evaluation questions in a specified Markdown format.

## Command Line Arguments

The `main.py` script accepts the following command-line arguments:

- `--project_content_file` (Required): Path to the file containing the detailed description of your technical project. This content will be used as the knowledge base for generating activities.
- `--output_file` (Required): Path to the output Markdown file where the generated activities will be saved.
- `--activity_types_suggestion_file` (Optional): Path to a text file containing a list of suggested activity types. If not provided, a default set of common technical activity types will be used.
- `--question_template_file` (Optional): Path to a text file containing the exact template for each evaluation question. If not provided, a default template (as seen in `knowledge/template_atividades.md`) will be used.

## Usage Examples

To run the crew, navigate to the project's root directory in your terminal.

**1. Basic Usage (with default activity types and question template):**

Assume you have your technical project content in a file named `my_project_content.md` in the root of your project.

```bash
uv run python src/atividade_generators/main.py
    --project_content_file ./my_project_content.md
    --output_file ./generated_activities.md
```

This command will generate activities and save them to `generated_activities.md`.

**2. Providing Custom Activity Type Suggestions:**

Create a file (e.g., `my_activity_types.txt`) with a list of activity types, one per line.
Example `my_activity_types.txt`:

```
analysis of code
error identification
behavior prediction
implementation completion
architectural analysis
conceptual debugging
flow interpretation
```

Then, run the command:

```bash
uv run python src/atividade_generators/main.py
    --project_content_file ./my_project_content.md
    --output_file ./generated_activities.md
    --activity_types_suggestion_file ./my_activity_types.txt
```

**3. Providing a Custom Question Template:**

Create a file (e.g., `my_question_template.txt`) with your desired question format.
Example `my_question_template.txt`:

```
### Problem {N}
**Type of Challenge:**
**Learning Objective Tested:**
**Scenario:**
**Relevant Code Snippet:**
**Question:**
**Expected Solution Summary (for instructor):**
```

Then, run the command:

```bash
uv run python src/atividade_generators/main.py
    --project_content_file ./my_project_content.md
    --output_file ./generated_activities.md
    --question_template_file ./my_question_template.txt
```

**4. Using All Options:**

You can combine all optional arguments as needed:

```bash
uv run python src/atividade_generators/main.py
    --project_content_file ./my_project_content.md
    --output_file ./generated_activities.md
    --activity_types_suggestion_file ./my_activity_types.txt
    --question_template_file ./my_question_template.txt
```

## Output

The output file (e.g., `generated_activities.md`) will be a Markdown document structured as follows:

```markdown
# Atividades de Fixação — [Nome do Projeto]

## Objetivos Identificados

(summary of pedagogical objectives extracted from your project content)

## Tipos de Atividade Selecionados

(list of the 5 chosen activity types)

---

## Atividades Avaliativas

[Question 1, formatted according to the template]
[Question 2, formatted according to the template]
[Question 3, formatted according to the template]
[Question 4, formatted according to the template]
[Question 5, formatted according to the template]
```

### Moodle XML Compatibility

The activity generator now includes a specialist agent that reads the official Moodle documentation on its XML question format. This means that while the direct output remains in Markdown, the underlying generation process is informed by Moodle's XML structure. This enhances the potential for future integration or manual conversion of the generated activities into Moodle-compatible formats. The generated activities aim to be conceptually compatible with Moodle's question types.

---

### Commando para geral na pasta do windows

```bash
uv run python src/atividade_generators/main.py --project_content_file /mnt/c/Users/saoflfer/Documents/PROJETOS/PNAAT/26.03.25\ -\ Atividades\ para\ o\ presencial/conteudo/aula3/1_task/conteudo.md --output_file /mnt/c/Users/saoflfer/Documents/PROJETOS/PNAAT/26.03.25\ -\ Atividades\ para\ o\ presencial/conteudo/aula3/1_task/output.md --question_template_file ./test_folder/template_quiz.md
```
