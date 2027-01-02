def estimate_cost(usage, input_price, output_price):
    input_usage = usage.total_input_tokens
    output_thinking_usage = usage.total_thought_tokens + usage.total_output_tokens

    input_cost = (input_usage * input_price) / 1_000_000
    output_thinking_cost = (output_thinking_usage * output_price) / 1_000_000

    return input_cost + output_thinking_cost