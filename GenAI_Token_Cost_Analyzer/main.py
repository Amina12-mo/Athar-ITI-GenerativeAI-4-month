
# Task: Chat Completion API

import os 
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

Api_Key = os.getenv("OPENAI_API_KEY")
Model_name = os.getenv("MODEL_NAME")

input_price = float(os.getenv("input_price"))
cached_input_price = float(os.getenv("cached_input_price"))
cache_write_price = float(os.getenv("cache_write_price"))
output_price = float(os.getenv("output_price"))




def calculate_cost(
    input_tokens,
    output_tokens,
    cached_tokens,
    cache_write_tokens,
    input_price,
    cached_input_price,
    cache_write_price,
    output_price
):
    """Calculate a request cost from token usage and per-million-token prices.

    Args:
        input_tokens: Total prompt tokens reported by the API.
        output_tokens: Completion tokens reported by the API.
        cached_tokens: Prompt tokens that received the cached-input discount.
        cache_write_tokens: Prompt tokens charged by the cache-write pricing tier.
        input_price: Standard input-token price in USD per 1 million tokens.
        cached_input_price: Cached input-token price in USD per 1 million tokens.
        cache_write_price: Cache-write price in USD per 1 million tokens.
        output_price: Output-token price in USD per 1 million tokens.

    Returns:
        A dictionary containing the cost of each token category and the
        combined total, with all values measured in USD.

    Notes:
        Cached and cache-write tokens are excluded from the regular input
        token count so they are not charged twice.
    """

    # Regular input excludes cached and cache-write tokens
    regular_input = (
        input_tokens - cached_tokens - cache_write_tokens
    )


    input_cost = (
        regular_input * input_price
    ) / 1000000

    cached_cost = (
        cached_tokens * cached_input_price
    ) / 1000000

    cache_write_cost = (
        cache_write_tokens * cache_write_price
    ) / 1000000

    output_cost = (
        output_tokens * output_price
    ) / 1000000

    total_cost = (
        input_cost
        + cached_cost
        + cache_write_cost
        + output_cost
    )

    return {
        "input_cost": input_cost,
        "cached_cost": cached_cost,
        "cache_write_cost": cache_write_cost,
        "output_cost": output_cost,
        "total_cost": total_cost
    }

# print(f"API Key: {Api_Key}")
# print(f"Model Name: {Model_name}")
    
# Validate configuration
if not Api_Key:
    raise ValueError("API Key is missing. Check your .env file.")

if not Model_name:
    raise ValueError("Model name is missing. Check your .env file.")


client = OpenAI(api_key=Api_Key)

user_prompt = input("Enter your prompt: ") 

try:
    response = client.chat.completions.create(
        model = Model_name,
        messages = [
           {
               "role" : "system" ,
               "content" : "You are a helpful assistant."
           }
           ,
           {
                "role" : "user" ,
                "content" : user_prompt
           }
        ]
    )
    
    # print("Response from the model: ")
    # print(response)
    response_content = response.choices[0].message.content
    print("\n========== AI RESPONSE ==========")
    print("Response from the model: ")   
    print(response_content)
    
    print("\n========== API INFORMATION ==========")
    print("Model:", response.model)
    print("Finish Reason:", response.choices[0].finish_reason)
    # Extract token usage
    print("\n========== TOKEN USAGE ==========")
    prompt_tokens = response.usage.prompt_tokens
    completion_tokens = response.usage.completion_tokens
    total_tokens = response.usage.total_tokens
    
    # Get cached and cache write tokens
    prompt_details = response.usage.prompt_tokens_details
    cached_tokens = prompt_details.cached_tokens 
    cache_write_tokens = prompt_details.cache_write_tokens 
    
    print("Input Tokens:", prompt_tokens)
    print("Output Tokens:", completion_tokens)
    print("Cached Tokens:", cached_tokens)
    print("Cache Write Tokens:", cache_write_tokens)
    print("Total Tokens:", total_tokens)
    
    cost = calculate_cost(
        input_tokens=prompt_tokens,
        output_tokens=completion_tokens,
        cached_tokens=cached_tokens,
        cache_write_tokens=cache_write_tokens,
        input_price=input_price,
        cached_input_price=cached_input_price,
        cache_write_price=cache_write_price,
        output_price=output_price
    )

    print("\n========== COST ANALYSIS ==========")
    print(f"Input Cost: ${cost['input_cost']:.6f}")
    print(f"Cached Cost: ${cost['cached_cost']:.6f}")
    print(f"Cache Write Cost: ${cost['cache_write_cost']:.6f}")
    print(f"Output Cost: ${cost['output_cost']:.6f}")
    print(f"Total Cost: ${cost['total_cost']:.6f}")

except Exception as e:
    print("An error occurred while processing your request:", str(e))
    
    