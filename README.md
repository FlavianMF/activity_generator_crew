# AtividadeGenerators Crew

Welcome to the AtividadeGenerators Crew project! This system, powered by [crewAI](https://crewai.com), is designed to autonomously generate comprehensive class activities and assessment questions based on provided project content. Its primary goal is to assist educators and content creators by transforming raw material into structured, theoretical, and conceptual questions suitable for final evaluations, ensuring deep understanding of the subject matter.

Key features include:
-   **Automated Activity Generation:** Converts project content (e.g., Markdown files) into engaging class activities.
-   **Theoretical and Conceptual Questioning:** Specifically designed to generate questions that test understanding of core concepts and architectural principles, ideal for assessments.
-   **Organized Output:** Automatically creates a structured output, saving the final activities to a specified file and all intermediate processing steps to a dedicated `process` subfolder.
-   **Batch Processing Capability:** Easily generate activities for multiple projects or classes through a simple scripting mechanism.

Welcome to the AtividadeGenerators Crew project, powered by [crewAI](https://crewai.com). This template is designed to help you set up a multi-agent AI system with ease, leveraging the powerful and flexible framework provided by crewAI. Our goal is to enable your agents to collaborate effectively on complex tasks, maximizing their collective intelligence and capabilities.

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:

```bash
crewai install
```

### Customizing

**Add your `OPENAI_API_KEY` into the `.env` file**

- Modify `src/atividade_generators/config/agents.yaml` to define your agents
- Modify `src/atividade_generators/config/tasks.yaml` to define your tasks
- Modify `src/atividade_generators/crew.py` to add your own logic, tools and specific args
- Modify `src/atividade_generators/main.py` to add custom inputs for your agents and tasks

## Running the Project

To leverage the AtividadeGenerators Crew, you'll primarily interact with the `main.py` script, providing your project content and specifying output locations.

### Single Project Generation

To generate activities for a single project, execute `main.py` with the following arguments:

```bash
uv run python src/atividade_generators/main.py \\
    --project_content_file <path/to/your/project/conteudo.md> \\
    --output_file <path/to/desired/output/activities.md> \\
    --question_template_file ./test_folder/template_quiz.md
```

**Argument Details:**
-   `--project_content_file`: Specifies the input Markdown file containing your project's core content. This is the source material for activity generation.
-   `--output_file`: Defines the path where the final generated activities will be saved. All intermediate processing files will be stored in a `process` subfolder created within the directory of this specified output file (e.g., if `output.md` is in `class1/projectA/`, intermediate files go to `class1/projectA/process/`).
-   `--question_template_file`: Points to a template Markdown file (e.g., `./test_folder/template_quiz.md`) that dictates the desired format for the generated questions.

### Batch Processing Multiple Projects

For scenarios involving multiple classes or projects, you can use the `commands.sh` script to automate the generation of individual `uv run` commands. This script is designed to traverse a directory structure (e.g., `class_folder/project_folder/conteudo.md`) and create a list of commands, each targeting a specific project.

1.  **Configure `commands.sh`**:
    Edit `commands.sh` to adjust the `BASE_DIR` variable to the root directory where your class/project folders are located.

2.  **Generate Commands**:
    Execute `commands.sh` to generate a list of `uv run` commands, which will be saved into `generated_commands.txt`:

    ```bash
    ./commands.sh
    ```

3.  **Execute Generated Commands**:
    Review `generated_commands.txt` and then execute the commands within it. You can do this by sourcing the file or running each command individually:

    ```bash
    # Option 1: Execute all commands sequentially
    bash generated_commands.txt

    # Option 2: Execute each command manually from the file
    # (open generated_commands.txt and copy-paste)
    ```

This allows you to efficiently process a large number of content files with minimal manual intervention.

## Understanding Your Crew

The AtividadeGenerators Crew is an intelligent system orchestrated by multiple AI agents, each assigned specific roles and equipped with specialized tools. These agents collaborate on a series of tasks, defined in `src/atividade_generators/config/tasks.yaml`, to achieve the overarching goal of activity generation.

-   **Agent Roles (`src/atividade_generators/config/agents.yaml`):** Defines the persona, goals, and capabilities of each agent within the crew. Agents might include roles like "Content Analyzer," "Question Designer," or "Markdown Formatter," each contributing their expertise.
-   **Task Definitions (`src/atividade_generators/config/tasks.yaml`):** Outlines the steps and objectives the agents must fulfill. Tasks are meticulously designed to guide the crew from initial content analysis through question generation and final output formatting. Notably, the `build_activities_task` is specifically crafted to emphasize theoretical and conceptual questions for comprehensive assessments.
-   **Crew Orchestration (`src/atividade_generators/crew.py`):** This script ties everything together, defining the workflow, agents, and tasks. It handles the dynamic input and output paths, ensuring intermediate files are saved to a `process` subfolder and the final output goes to the user-specified destination.
-   **Input Handling (`src/atividade_generators/main.py`):** Responsible for parsing command-line arguments, setting up the environment, creating necessary output directories (like the `process` subfolder), and initiating the CrewAI workflow with the provided inputs.

## Support

For support, questions, or feedback regarding the AtividadeGenerators Crew or crewAI.

- Visit our [documentation](https://docs.crewai.com)
- Reach out to us through our [GitHub repository](https://github.com/joaomdmoura/crewai)
- [Join our Discord](https://discord.com/invite/X4JWnZnxPb)
- [Chat with our docs](https://chatg.pt/DWjSBZn)

Let's create wonders together with the power and simplicity of crewAI.

uv python src/atividade_generators/main.py --project_content_file ./test_folder/class2/conteudo.md --output_file ./test_folder/class2/output.md --question
