import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import json
import argparse
import time

from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file

from call_function import call_function

from prompts import system_prompt


def parse_params():

    parser = argparse.ArgumentParser(description="Prime Agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    return messages, args


def configure():

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("Gemini API key not loaded from env")

    client = genai.Client(api_key=api_key)

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )

    config = types.GenerateContentConfig(
        system_instruction=system_prompt, 
        temperature=0,
        tools=[available_functions],
    )

    return client, config


def handle_called_functions(functions, verbose=False):

    function_results = []

    for fc in functions:
        function_call_result = call_function(fc, verbose)

        if not function_call_result.parts:
            raise RuntimeError(f"No parts returned from function call: {fc.name}")
        elif not function_call_result.parts[0].function_response:
            raise RuntimeError(f"Function call did not return a valid function response: {fc.name}")
        elif not function_call_result.parts[0].function_response.response:
            raise RuntimeError(f"Function call did not return a result: {fc.name}")

        function_results.append(function_call_result.parts[0])

    # if verbose:
    #     if function_results:
    #         print(f"Function results >> {list(map(lambda x: x.name, function_results))}")

    return function_results
    

def print_response(response, args):

    print(f"User prompt: {args.user_prompt}")
    
    if response.usage_metadata:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    else:
        raise RuntimeError("No usage metadata found in response")

    if response.function_calls:
        print(f"\nFunctions called ->> {list(map(lambda x: x.name, response.function_calls))}")


def main():
    print("Hello from " + "prime-agent!".upper())
    print("===" * 10)

    messages, args = parse_params() 

    client, config = configure()

    response = None

    for _ in range(5):

        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=config,
            )

            if response.candidates:
                messages.append(response.candidates[0].content)

        except Exception as e:
            raise RuntimeError(f"Error during content generation: {e}")
        
        if args.verbose:
            print_response(response, args)

        if response.function_calls:
            function_results = handle_called_functions(response.function_calls, args.verbose)

            #print(f"\nFunction results: {json.dumps(function_results, indent=2)}")

            messages.append(
                types.Content(role="user", parts=function_results)
            )
        elif response.text:
            print(f"\nFinal response: {response.text}")
            break

if __name__ == "__main__":
    main()
