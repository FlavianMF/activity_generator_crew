from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai_tools import ScrapeWebsiteTool

@CrewBase
class ActivityGeneratorCrew:
    """
    Crew to generate class activities based on project content and a template.
    """

    agents: List[BaseAgent]
    tasks: List[Task]

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def research_project_analyzer(self) -> Agent:
        return Agent(
            config=self.agents_config["research_project_analyzer"],  # type: ignore[index]
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def objective_identifier(self) -> Agent:
        return Agent(
            config=self.agents_config["objective_identifier"],  # type: ignore[index]
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def activity_selector(self) -> Agent:
        return Agent(
            config=self.agents_config["activity_selector"],  # type: ignore[index]
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def activity_builder(self) -> Agent:
        return Agent(
            config=self.agents_config["activity_builder"],  # type: ignore[index]
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def moodle_xml_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config["moodle_xml_specialist"], # type: ignore[index]
            verbose=True,
            allow_delegation=False,
            tools=[ScrapeWebsiteTool()],
        )

    @task
    def analyze_project_task(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_project_task"],  # type: ignore[index]
            agent=self.research_project_analyzer(),
            output_file="project_analysis.md",
        )

    @task
    def identify_objectives_task(self) -> Task:
        return Task(
            config=self.tasks_config["identify_objectives_task"],  # type: ignore[index]
            agent=self.objective_identifier(),
            context=[self.analyze_project_task()],
            output_file="identified_objectives.md",
        )

    @task
    def select_activities_task(self) -> Task:
        return Task(
            config=self.tasks_config["select_activities_task"],  # type: ignore[index]
            agent=self.activity_selector(),
            context=[self.identify_objectives_task()],
            output_file="selected_activities.md",
        )

    @task
    def build_activities_task(self) -> Task:
        return Task(
            config=self.tasks_config["build_activities_task"],  # type: ignore[index]
            agent=self.activity_builder(),
            context=[
                self.read_moodle_xml_docs_task(), # Provides Moodle XML format context
                self.analyze_project_task(), # Provides project_content context
                self.identify_objectives_task(), # Provides identified_objectives context
                self.select_activities_task() # Provides selected_activity_types context
            ],
            output_file="final_activities.md", # The final output
        )

    @task
    def read_moodle_xml_docs_task(self) -> Task:
        return Task(
            config=self.tasks_config["read_moodle_xml_docs_task"], # type: ignore[index]
            agent=self.moodle_xml_specialist(),
        )

    @crew
    def crew(self) -> Crew:
        """Creates the ActivityGeneratorCrew."""
        return Crew(
            agents=self.agents,
            tasks=[
                self.read_moodle_xml_docs_task(),
                self.analyze_project_task(),
                self.identify_objectives_task(),
                self.select_activities_task(),
                self.build_activities_task(),
            ],
            process=Process.sequential,
            verbose=True,
        )