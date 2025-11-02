from crewai import Agent
import os

class QualityCheckerAgent(Agent):
    def run(self, image_path: str, metadata: dict) -> dict:
        """Simple quality check placeholder."""
        exists = os.path.exists(image_path)
        status = "ok" if exists else "failed"
        return {"status": status, "checked_image": image_path}
