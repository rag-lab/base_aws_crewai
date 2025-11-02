import boto3, json, base64, os
from crewai import Agent
from dotenv import load_dotenv

load_dotenv()
bedrock = boto3.client('bedrock-runtime', region_name=os.getenv("AWS_REGION"))

class ImageGenAgent(Agent):
    def run(self, refined_prompt: str, params: dict) -> dict:
        """Call AWS Nova Canvas via Bedrock to generate an image."""
        body = {
            "text_prompts": [{"text": refined_prompt}],
            "image_generation_config": {
                "width": params.get("width", 1024),
                "height": params.get("height", 1024),
                "cfg_scale": params.get("cfg_scale", 7.0)
            }
        }

        response = bedrock.invoke_model(
            modelId="amazon.nova-canvas-v1:0",
            body=json.dumps(body).encode("utf-8")
        )
        payload = json.loads(response["body"].read())
        image_b64 = payload["artifacts"][0]["base64"]

        # Save locally for viewing
        image_bytes = base64.b64decode(image_b64)
        output_path = "output.png"
        with open(output_path, "wb") as f:
            f.write(image_bytes)

        return {"image_path": output_path, "metadata": params}
