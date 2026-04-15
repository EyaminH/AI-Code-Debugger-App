from google import genai
from dotenv import load_dotenv
import os
import io

#loading the env variable
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")


#initializing a client
client = genai.Client(api_key=api_key)

def ans_generator(images, option):
    prompt = f"Find errors and provide {option} of the images in note format at max 100 words, make sure to add necessary markdown to diffrentiate diffrent section"
    
    response = client.models.generate_content(
        model = 'gemini-3-flash-preview',
        contents=[images, prompt]
    )
    
    return response.text
