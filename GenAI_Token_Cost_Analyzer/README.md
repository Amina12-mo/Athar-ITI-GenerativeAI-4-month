# GenAI Token Cost Analyzer

A command-line Python example that sends a prompt to a chat-completion model,
reports API and token usage details, and estimates the request cost from
per-million-token prices.

## Requirements

- Python 3.10 or newer
- An API key for the configured OpenAI-compatible service
- The `openai` and `python-dotenv` Python packages

## Configuration

| Variable | Purpose |
|---|---|
| `OPENAI_API_KEY` | API credential used by the OpenAI client |
| `MODEL_NAME` | Chat-completion model identifier |
| `input_price` | Standard input cost in USD per 1 million tokens |
| `cached_input_price` | Cached input cost in USD per 1 million tokens |
| `cache_write_price` | Cache-write cost in USD per 1 million tokens |
| `output_price` | Output cost in USD per 1 million tokens |

## Behavior

1. Loads environment variables and validates the API key and model name.
2. Creates an OpenAI client.
3. Prompts for a user message.
4. Sends the message with a fixed system instruction.
5. Prints the generated response, finish reason, and token usage.
6. Separates regular, cached, and cache-write prompt tokens before calculating
   and printing category costs and the total cost.

## Cost formula

```text
regular_input = input_tokens - cached_tokens - cache_write_tokens

input_cost       = regular_input * input_price / 1,000,000
cached_cost      = cached_tokens * cached_input_price / 1,000,000
cache_write_cost = cache_write_tokens * cache_write_price / 1,000,000
output_cost      = output_tokens * output_price / 1,000,000
total_cost       = sum of the four category costs
```

All printed cost values are in USD. API usage fields and pricing availability
can vary by provider and model.
