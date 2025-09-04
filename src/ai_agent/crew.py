from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class AiAgent():
    """AiAgent crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def intake_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['intake_agent'], # type: ignore[index]
            verbose=True
        )

    @agent
    def birth_details_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['birth_details_agent'], # type: ignore[index]
            verbose=True
        )

    @task
    def intake_task(self) -> Task:
        return Task(
            config=self.tasks_config['intake_task'], # type: ignore[index]
            agent=self.intake_agent()
        )

    @task
    def birth_details_task(self) -> Task:
        return Task(
            config=self.tasks_config['birth_details_task'], # type: ignore[index]
            agent=self.birth_details_agent(),
            context=[self.intake_task()]
        )

    @crew
    def crew(self) -> Crew:
        """Creates the AiAgent crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
