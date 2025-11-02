from crewai import Agent

class PromptDesignerAgent(Agent):
    def run(self, user_prompt: str) -> dict:
        """Refine the user prompt to be descriptive and stylistically rich."""
        refined = f"A high-quality, photorealistic image of {user_prompt}, ultra-detailed, cinematic lighting."
        params = {
            "width": 1024,
            "height": 1024,
            "cfg_scale": 7.5
        }
        return {"refined_prompt": refined, "params": params}
