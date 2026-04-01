#!/usr/bin/env python
import argparse
from pathlib import Path

from atividade_generators.crew import ActivityGeneratorCrew

def run():
    parser = argparse.ArgumentParser(description="Generate class activities from project content.")
    parser.add_argument(
        "--project_content_file",
        type=str,
        required=True,
        help="Path to the file containing the project description content."
    )
    parser.add_argument(
        "--output_file",
        type=str,
        required=True,
        help="Path to the output Markdown file where activities will be saved."
    )
    parser.add_argument(
        "--activity_types_suggestion_file",
        type=str,
        help="Optional: Path to a file containing suggested activity types."
    )
    parser.add_argument(
        "--question_template_file",
        type=str,
        help="Optional: Path to a file containing the question template. If not provided, a default one will be used."
    )
    args = parser.parse_args()

    # Read the base activity template from the knowledge folder
    template_path = Path(__file__).parent / ".." / ".." / "knowledge" / "template_atividades.md"
    base_template = template_path.read_text(encoding="utf-8")

    # Read project content
    project_content_raw = Path(args.project_content_file).read_text(encoding="utf-8")

    # Read optional activity types suggestion or use default
    activity_types_suggestion = ""
    if args.activity_types_suggestion_file:
        activity_types_suggestion = Path(args.activity_types_suggestion_file).read_text(encoding="utf-8")
    else:
        activity_types_suggestion = """- análise de código
- identificação de erros
- previsão de comportamento
- completar implementação
- análise arquitetural
- debugging conceitual
- interpretação de fluxo
"""

    # Read optional question template or use default
    question_template = ""
    if args.question_template_file:
        question_template = Path(args.question_template_file).read_text(encoding="utf-8")
    else:
        question_template = """### Questão {N}
**Tipo:**
**Objetivo avaliado:**
**Enunciado:**
**Trecho de código:**
**Pergunta:**
**Resposta esperada (resumo para instrutor):**
"""

    # Construct the full prompt for the Activity Builder agent
    full_template_prompt = base_template.replace("<<<CONTEUDO_DO_PROJETO>>>", project_content_raw)
    full_template_prompt = full_template_prompt.replace("<<<TIPOS_DE_ATIVIDADE_SUGERIDOS>>>", activity_types_suggestion)
    full_template_prompt = full_template_prompt.replace("<<<TEMPLATE_DE_QUESTAO>>>", question_template)

    # Determine and create the output/process directory for intermediate files
    output_dir = Path(args.output_file).parent
    process_output_dir = output_dir / "process"
    process_output_dir.mkdir(parents=True, exist_ok=True)

    # Initialize and run the crew
    crew = ActivityGeneratorCrew().crew()
    result = crew.kickoff(
        inputs={
            "raw_markdown_content": project_content_raw,
            "activity_types_suggestion": activity_types_suggestion,
            "question_template": question_template,
            "full_template_prompt": full_template_prompt,
            "process_output_dir": str(process_output_dir), # Pass the new directory
            "final_output_file": args.output_file, # Pass the final output file separately
        }
    )

    # Save the output
    Path(args.output_file).write_text(result.raw, encoding="utf-8")
    print(f"Activities generated and saved to {args.output_file}")

if __name__ == "__main__":
    run()