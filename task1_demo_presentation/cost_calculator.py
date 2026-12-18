"""
cost_calculator.py  -  Answer "What does it cost per run?" with real numbers.

Steps:
1. Run your agent a few times and note tokens used per LLM call
   (your API response has usage: input_tokens / output_tokens).
2. Put the numbers below.
3. Check current prices on your provider's pricing page and update PRICE_*.
"""

# ---- EDIT THESE ----
PRICE_INPUT_PER_MILLION = 3.00     # dollars per 1M input tokens (example value!)
PRICE_OUTPUT_PER_MILLION = 15.00   # dollars per 1M output tokens (example value!)

# One entry per LLM call in a typical run: (input_tokens, output_tokens)
CALLS_IN_ONE_RUN = [
    (1200, 150),   # plan step 1
    (1500, 120),   # plan step 2
    (1800, 200),   # draft email
    (2000, 100),   # final answer
]
RUNS_PER_MONTH = 1000
# --------------------


def cost_of_call(input_tokens, output_tokens):
    return (input_tokens / 1_000_000) * PRICE_INPUT_PER_MILLION + \
           (output_tokens / 1_000_000) * PRICE_OUTPUT_PER_MILLION


total_in = sum(c[0] for c in CALLS_IN_ONE_RUN)
total_out = sum(c[1] for c in CALLS_IN_ONE_RUN)
per_run = sum(cost_of_call(i, o) for i, o in CALLS_IN_ONE_RUN)

print(f"LLM calls per run : {len(CALLS_IN_ONE_RUN)}")
print(f"Input tokens      : {total_in}")
print(f"Output tokens     : {total_out}")
print(f"Cost per run      : ${per_run:.4f}")
print(f"Cost for {RUNS_PER_MONTH} runs : ${per_run * RUNS_PER_MONTH:.2f}")
print("\nTip: say 'about X cents per run, mostly input tokens' in your talk.")
