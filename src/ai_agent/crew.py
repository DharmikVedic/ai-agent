from typing import List
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from ai_agent.tools.email_tool import send_email
import os
from dotenv import load_dotenv


# Load .env variables
load_dotenv()
SENDER_EMAIL = os.getenv("GMAIL_EMAIL")
MODEL_NAME = os.getenv("CREWAI_MODEL")
API_KEY = os.getenv("OPENAI_API_KEY")


@CrewBase
class AiAgentCrew():
    """AiAgentCrew for sending emails with multiple sequential tasks"""

    # -------------------- AGENT --------------------
    @agent
    def email_agent(self) -> Agent:
        """Agent that generates email content and sends emails"""
        config = {
            "role": "Email Assistant",
            "goal": "Generate professional email subject and body, then send emails",
            "backstory": """You are an AI assistant specialized in creating professional emails. 
            You take minimal input from users and generate complete, well-formatted email subject and body.
            You always preview the email to the user before sending and only send when the user confirms.""",
            "verbose": True,
            "allow_delegation": False
        }
        
        # Set the model if specified
        if MODEL_NAME:
            config["model"] = MODEL_NAME
            
        # Set API key if provided
        if API_KEY:
            config["api_key"] = API_KEY
            
        # Only add tools if we have a sender email
        if SENDER_EMAIL:
            config["tools"] = [send_email]
            
        return Agent(**config)

    # -------------------- TASKS --------------------
    @task
    def generate_email_task(self) -> Task:
        """Task to generate email subject and body"""
        return Task(
            description="""Based on the information provided by the user, generate a professional email with subject and body.
            Information: {information}
            Recipient: {recipient_email}
            
            Create a well-structured, professional email that includes:
            1. A subject line
            2. A greeting addressed to the recipient
            3. Body content based on the information
            4. A closing
            
            Format your response exactly like this:
            SUBJECT: [Your subject line here]
            BODY: 
            Dear [Recipient name or title],
            
            [Your email content here]
            
            Best regards,
            [Your name or signature]""",
            expected_output="A professional email with subject line and body content in the specified format",
            agent=self.email_agent()
        )

    @task
    def send_email_task(self) -> Task:
        """Task to send the email"""
        return Task(
            description="""Send the email to the recipient.
            Recipient: {recipient_email}
            
            First, extract the subject and body from the previous task's output.
            Then, use the send_email tool to send the email.
            Report success or failure of the email sending process.""",
            expected_output="Confirmation of email sending success or failure",
            agent=self.email_agent(),
            context=[self.generate_email_task()]
        )

    # -------------------- CREW --------------------
    @crew
    def crew(self) -> Crew:
        """Creates the AiAgentCrew"""
        return Crew(
            agents=[self.email_agent()],
            tasks=[
                self.generate_email_task(),
                self.send_email_task()
            ],
            process=Process.sequential,
            verbose=2
        )