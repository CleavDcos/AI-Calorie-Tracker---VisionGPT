from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")
openai_client = OpenAI(api_key=openai_api_key)

print("OpenAI client initialized successfully.")


# Use Markdown for better formatting
from IPython.display import display, Markdown

def print_markdown(text):
    display(Markdown(text))


# PIL is the Pillow library for image processing
from PIL import Image

image_filename = "pizza_slice.png"

img = Image.open(image_filename)

print(f"Image '{image_filename}' loaded successfully.")
print(f"Size: {img.size}")
print(f"Format: {img.format}")

display(img)

# keep image for later use
image_to_analyze = img