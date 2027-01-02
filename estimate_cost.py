def estimate_cost(usage, input_price, output_price):
    input_usage = usage.total_input_tokens
    output_thinking_usage = usage.total_thought_tokens + usage.total_output_tokens

    input_cost = (input_usage * 1.50) / 1000000
    output_thinking_cost = (output_thinking_usage * 7.50) / 1000000

    return input_cost + output_thinking_cost