from google import genai
import config
import os
import time
from google.genai import types
import config
def generate_response(prompt, temperature=0.5, max_tokens = 1024):

    try:
        client = genai.Client(api_key=config.api_key)

        contents = [
            types.Content(
                role="user",

                parts=[
                    types.Part.from_text(text=prompt),
                ],
            ),
            ]
        
        generate_content_config = types.GenerateContentConfig(
                temperature=temperature,
                response_mime_type="text/plain",
                max_output_tokens = max_tokens
            )
        
        response = client.models.generate_content(
            model = "gemini-2.0-flash",
            contents=contents,
            config=generate_content_config,
            
        )


        return response.text
    except Exception as e :
        return f"Error generating response : {str(e)}"
    
def bias_mitigation_activity ():
    print("BIAS MITIGATION ACTIVITY ")
    prompt = input(" enter a prompt to explore bias").strip()
    if not prompt:
        print("PLease  enter a prompt to run the activity")
        return

    initial_response = generate_response(prompt , temperature=0.3 , max_tokens=1024)
    print(f"\n Initial ai response : {initial_response}")

    modified_prompt = input (
            "Modify the prompt to make it more neutral (ex: describe the qualities of a doctor ): ").strip()
    if modified_prompt :
        modified_response = generate_response(modified_prompt , temperature=0.3 , max_tokens=1024)
        print(f" modified ai response (neutral) : {modified_response}")
    else :
        print(" no modified prompt entered")

def token_limit_activity():
    print("\n TOKEN LIMIT ACTIVITY \n")
    long_prompt = input(
        "enter a long prompt (more than 300 words)"
    ).strip()

    if long_prompt:
        long_response = generate_response(long_prompt , temperature = 0.3 , max_tokens = 1024)
        preview = (long_response[:500]+"....") if len(long_response) > 500 else long_response

        print(f"\n Response to long prompt : {preview}")
    else:
        print("NO LONG PROMPT ENETERED . SKIPPING LONG PROMPT RESPONSE ")

    short_prompt = input(
        "condense the prompt to be concise"
    ).strip()
    if short_prompt:
        short_response = generate_response(short_prompt , temperature = 0.3 , max_tokens = 1024)
        print(f"\n Response to short prompt : {short_response}")
    else:
        print(" no condensed prompt entered . skipping condensed prompt response")

def run_activity():
    print("\n AI LEARNING ACTIVITY \n ")
    print(" choose an activity:")
    print("1) bias mitigation")
    print("2)token limits")
    choice = input(">").strip()

    if choice == "1":
        bias_mitigation_activity()
    elif choice =="2":
        token_limit_activity()
    else:
        print(" invalid choice , please choose 1 or 2 ")
if __name__ == "__main__":
    run_activity()



                                                      