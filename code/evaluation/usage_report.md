# Token usage and cost

Run that produced `output.csv`: 500 requests.

| Provider | Model | Calls | Served from cache | Input tokens | Output tokens | Est. cost (USD) |
| --- | --- | --- | --- | --- | --- | --- |
| anthropic | claude-haiku-5-5 | 1485 | 1448 | 5,632,713 | 2,528,820 | 1.8277 |

- Total calls: 1,485
- Total tokens: 8,161,533 (5,632,713 input, 2,528,820 output)
- Average tokens per request: 16,323
- Estimated total cost: $1.8277
- Estimated cost per request: $0.00366

Cached calls are counted with the tokens of the original request, so totals show what the run costs from an empty cache. Prices are list prices per million tokens and ignore discounts.
