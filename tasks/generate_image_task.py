from crewai import Task
from agents.prompt_designer import PromptDesignerAgent
from agents.image_gen_agent import ImageGenAgent
from agents.quality_checker import QualityCheckerAgent

class GenerateImageTask(Task):
    def __init__(self):
        self.prompt_agent = PromptDesignerAgent()
        self.image_agent = ImageGenAgent()
        self.qc_agent = QualityCheckerAgent()

    def run(self, user_prompt: str):
        refined = self.prompt_agent.run(user_prompt)
        result = self.image_agent.run(refined["refined_prompt"], refined["params"])
        qc = self.qc_agent.run(result["image_path"], result["metadata"])
        return {"qc": qc, "image_path": result["image_path"]}
