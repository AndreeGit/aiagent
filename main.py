import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types, Client
import argparse

from call_function import available_functions, call_function
from prompts import system_prompt


def main():
    parser = argparse.ArgumentParser(description='Chatbot')
    parser.add_argument('user_prompt', type=str, help='User prompt')
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    verbose = args.verbose
    user_prompt = args.user_prompt

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("API key is required")

    client = genai.Client(api_key=api_key)

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]

    model_name = "gemini-2.5-flash"
    max_iterations = 20
    for i in range(max_iterations):
        response = client.models.generate_content(
            model=model_name,
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
            ),
        )
        if response.usage_metadata is None:
            raise RuntimeError("usage metadata is required")

        candidates = response.candidates
        if candidates is None or len(candidates) == 0:
            raise RuntimeError("no candidates returned")
        for candidate in candidates:
            messages.append(candidate.content)

        if verbose:
            print("User prompt:", user_prompt)
            print("Prompt tokens:", response.usage_metadata.prompt_token_count)
            print("Response tokens:", response.usage_metadata.candidates_token_count)
            print("Response:")
        if response.function_calls:
            function_responses = []
            for function_call in response.function_calls:
                if verbose:
                    print(f"Calling function {function_call.name}...")
                function_call_result = call_function(function_call, verbose=verbose)
                if len(function_call_result.parts) == 0:
                    raise RuntimeError(f"Function {function_call.name} returned no result")
                call_response = function_call_result.parts[0].function_response
                if call_response is None:
                    raise RuntimeError(f"Function {function_call.name} returned no response")
                if call_response.response is None:
                    raise RuntimeError(f"Function {function_call.name} returned no response content")
                if verbose:
                    print(f"-> {call_response.response}")
                part = types.Part(function_response=call_response)
                function_responses.append(part)

            if len(function_responses):
                messages.append(types.Content(role="user", parts=function_responses))
        else:
            print(response.text)
            return
    print(f"Error: More then {max_iterations} iterations!")
    sys.exit(1)

if __name__ == "__main__":
    main()

