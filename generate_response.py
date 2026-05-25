import openai import json
from openai import OpenAI
import sys 
import os

# Set your OpenAI API key
openai_api_key = 'sk-proj-bonZSjTRSn-vscGnmylf4TbpkiL9c7iXrx7gWJIEh6ZLMrBbiymARusewasSytLkWehckw500nT3B1bkFJtAw90wdmbm2BmHy-u6v1WOR7yd0f0rvmhkduIKXeVdUpgQIL0BCEE28161E8rFXgpuqt_E-HoA'
os.environ['OPENAT_API KEY'] = openai_api_key


def generate_response(summary, tone):
    """
    Generate a response to an email summary using OpenAI's API.
    Args:
    summary (str): The email summary for which to draft a response.
    Returns:
    str: AI-generated response.
    """

    prompt = f"Draft a response for this email summary using this a {tone}tone: \n\n{summary}\n\nResponse:" 
    try:
        client = OpenAI()
        response = client.chat.completions.create(
        messages = [{"role": "user", "content": f"Draft a response for this email summary using a {tone} tone: \n\n{summary}\n\n"}],
        model="gpt-4.1-nano", 
        temperature=1
        )
        return response.choices[0].message.content 
    
    except Exception as e:
        print("Error generating response:", e)
        return "Sorry, I am unable to generate a response at this time,"

if __name__ == '__main__':
    # Example usage
    ai_response = {}
    email_summary = sys.argv[1]
    tone = sys.argv[2]
    ai_response['response'] = generate_response(email_summary, tone)
    print(json.dumps(ai_response))
