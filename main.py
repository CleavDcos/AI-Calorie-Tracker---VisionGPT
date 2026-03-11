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



#Now sending the image to GPT
#Note that GPT takes image as an URL or in encoded string format, i.e  base64, we will use this

#read and write files to memory
import io
import base64


# This function converts an image into a special text format (called base64)
# This is used if we want to send an image to OpenAI’s API

# This function works with two types of inputs: 
# (1) A file path: a string that tells the function where the image is stored on your computer.
# (2) An image object: a photo already loaded in memory using the PIL library (Python Imaging Library).

def encode_image_to_base64(image_path_or_pill):
    if isinstance(image_path_or_pill, str): #If its a file path
        #Check in ur computer if file exists
        if not os.path.exists(image_path_or_pill):
            raise FileNotFoundError(f"File '{image_path_or_pill}' not found.")
        #Open the image file and read it as binary data
        with open(image_path_or_pill, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode("utf-8")
        
    elif isinstance(image_path_or_pill, Image.Image): #if its the second type of input ie PIL Image object
        buffer = io.BytesIO() #create a temporary storage area in memory
        image_format = image_path_or_pill.format or "JPEG"  # Default to JPEG if format unknown
        image_path_or_pill.save(buffer, format=image_format)
        return base64.b64encode(buffer.getvalue()).decode("utf-8")
    else:
        raise ValueError("Input must be a file path or PIL Image object")
    

#Define a function to query GPT model
def query_openai_vision(client, image, prompt, model="gpt-4o-mini", max_tokens=100):
    """
    Function to query OpenAI's vision model with an image
    
    Args:
        client: The OpenAI client
        image: PIL Image object to analyze
        prompt: Text prompt to send with the image
        model: OpenAI model to use (default: gpt-4o)
        max_tokens: Maximum tokens in response (default: 100)
        
    Returns:
        The model's response text or an error message
    """
    #Encode the image
    base64_image = encode_image_to_base64(image)

    try:
        #message paytload
        messages = [
            {
                "role":"user",
                "content": [
                    {"type":"text", "text":prompt},
                    {
                        "type":"image_url",
                        "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}
                    },
                ],
            }
        ]
        
        #Make the API call
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            max_tokens=max_tokens,
        )

        return response.choices[0].message.content
    except Exception as e:
        return f"An error occurred: {str(e)}"
    

#Define the prompt 
food_recognition_prompt = """
# Nutritional Analysis Task

## Context
You are a nutrition expert analyzing food images to provide accurate nutritional information.

## Instructions
Analyze the food item in the image and provide estimated nutritional information based on your knowledge.

## Input
- An image of a food item

## Output
Provide the following estimated nutritional information for a typical serving size or per 100g:
- food_name (string)
- serving_description (string, e.g., '1 slice', '100g', '1 cup')
- calories (float)
- fat_grams (float)
- protein_grams (float)
- confidence_level (string: 'High', 'Medium', or 'Low')

**IMPORTANT:** Respond ONLY with a single JSON object containing these fields. Do not include any other text, explanations, or apologies. The JSON keys must match exactly: "food_name", "serving_description", "calories", "fat_grams", "protein_grams", "confidence_level". If you cannot estimate a value, use `null`.

Example valid JSON response:
{
  "food_name": "Banana",
  "serving_description": "1 medium banana (approx 118g)",
  "calories": 105.0,
  "fat_grams": 0.4,
  "protein_grams": 1.3,
  "confidence_level": "High"
}
"""


#Call function
print("🤖 Querying OpenAI Vision...")
openai_description = query_openai_vision(
    openai_client,
    image_to_analyze,
    food_recognition_prompt
)
print(openai_description)