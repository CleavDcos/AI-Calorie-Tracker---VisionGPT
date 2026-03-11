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
Context: I'm analayzing a food image for calorie tracking application.
Instruction: Please identify the food items in the image and provide an estimate of their calorie content.
Input: The image which I am about to share
Output: Provide the name of the food, a brief description of what you see and if possible, the amount of calories, somewhat in the following manner:
Food: <food name>
Description: <short description>
Estimated Calories: <number> kcal
"""

#Call function
print("🤖 Querying OpenAI Vision...")
openai_description = query_openai_vision(
    openai_client,
    image_to_analyze,
    food_recognition_prompt
)
print(openai_description)