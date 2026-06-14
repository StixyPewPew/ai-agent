import os
import argparse
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.prompts import system_prompt
from functions.call_function import available_functions, call_function



def main():

    load_dotenv()

    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("The API Key was not found or returned a None value.")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description = "Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):

        try:
            response = client.models.generate_content(
                model = "gemini-2.5-flash", 
                contents = messages,
                config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
            )
        except Exception as e:
            #print("Call to gemini 2.5 flash failed?")
            print(f"CALL FAILED: {e}") #The previous line was the Exception call initially given by the assignment, but this might be better.
            return
        
        list_of_args = response.function_calls
        result = []

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        
        if args.verbose:
            print("User prompt:", args.user_prompt)
            print("Prompt tokens:", response.usage_metadata.prompt_token_count)
            print("Response tokens:", response.usage_metadata.candidates_token_count) 

        if list_of_args:
            for each_call in response.function_calls:
                function_call_result = call_function(each_call, args.verbose)
                if not function_call_result.parts:
                    raise Exception("Missing Part")
            
                function_response = function_call_result.parts[0].function_response

                if function_response is None:
                    raise Exception("Missing function response")

                if function_response.response is None:
                    raise Exception("Missing response in function response")
            
                if args.verbose:
                    print(f"-> {function_response.response}")
            
                result.append(function_call_result.parts[0])
            messages.append(types.Content(role="user", parts=result))
        
        else:
            print(response.text)
            return
        
    #sys.exit("The loop iterated 20 times without coming up with a solution")


if __name__ == "__main__":
    main()