import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.environ.get("GITHUB_TOKEN")
)

try:
    print("Trying to generate image with flux-1-schnell...")
    response = client.images.generate(
        model="black-forest-labs-flux-1-schnell", # Common name on Azure/GitHub
        prompt="A simple white square",
        n=1,
    )
    print("Success!")
    print(response.data[0])
except Exception as e:
    print(f"Failed: {e}")

try:
    print("\nTrying to list models again...")
    models = client.models.list()
    for m in models:
        if 'flux' in m.id.lower() or 'sdxl' in m.id.lower():
            print(f"Found model: {m.id}")
except Exception as e:
    print(f"Listing failed: {e}")
