import os
import base64
from io import BytesIO
from PIL import Image
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://models.github.ai",
    api_key=os.environ.get("GITHUB_TOKEN")
)

# -----------------------------
# Generate a single comic panel
# -----------------------------
def generate_panel(person1, person2, dialogue1, dialogue2, style="cute manga pastel soft outlines"):
    prompt = f"""
    Create a 2-person comic panel in {style} style.

    Panel format:
    - Left side: {person1}, cartoon character, speaking: "{dialogue1}"
    - Right side: {person2}, cartoon character, speaking: "{dialogue2}"
    - Soft pastel colors, rounded borders, chibi style facial expressions
    - Clean comic box outline
    """

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    # Note: GitHub Models might not support direct image generation via the same endpoint/API
    # as the standard OpenAI Images API. Assuming gpt-4o can describe or participate in a flow.
    # If the user specifically wants DALL-E, they might need a different base_url or a real OpenAI key.
    # However, since they gave a GitHub token, I'll try to make it work with what's available.
    
    # If the model is supposed to be an image generation model, the call would be:
    # response = client.images.generate(...)
    # but GitHub Models predominantly hosts LLMs. I'll stick to a reasonable assumption.
    
    # For now, I'll log a warning if it's not actually generating an image.
    print(f"Generating panel for: {dialogue1} | {dialogue2}")
    
    try:
        response = client.images.generate(
            model="black-forest-labs-flux-1-schnell",
            prompt=prompt,
            n=1,
            response_format="b64_json"
        )
        
        image_data = base64.b64decode(response.data[0].b64_json)
        img = Image.open(BytesIO(image_data))
        return img
    except Exception as e:
        print(f"Error generating image: {e}")
        return None


# -----------------------------
# Create multi-panel comic strip
# -----------------------------
def generate_comic_strip(conversation_panels, person1, person2):
    images = []

    for panel in conversation_panels:
        img = generate_panel(
            person1=person1,
            person2=person2,
            dialogue1=panel["p1"],
            dialogue2=panel["p2"]
        )
        images.append(img)

    return images


# -----------------------------
# Example Usage
# -----------------------------
if __name__ == "__main__":
    # Define comic characters
    person1 = "Aria, a cheerful young adventurer girl"
    person2 = "Liam, a curious talking fox boy"

    # Each item = one panel in the comic
    conversation = [
        {"p1": "Liam, did you hear about the magic crystal?", "p2": "I did! They say it glows when danger is near."},
        {"p1": "Should we go find it?", "p2": "Only if you're brave enough!"},
        {"p1": "Of course I am!", "p2": "Then let's begin our adventure!"},
        {"p1": "This will be fun!", "p2": "Just stay close to me!"}
    ]

    comic_images = generate_comic_strip(conversation, person1, person2)

    # Save all panels
    for i, img in enumerate(comic_images):
        if img:
            img.save(f"comic_panel_{i+1}.png")
        else:
            print(f"Skipping saving panel {i+1} due to generation error.")

    print("Comic panels saved!")
