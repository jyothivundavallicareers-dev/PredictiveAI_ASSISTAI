# STATUS: DO NOT MODIFY (used for baseline evaluation & A/B testing)

import json
from prompts.fewshot_examples_v1 import FEWSHOT_EXAMPLES_V1
from prompts.base_prompt_v1 import BASE_PROMPT_V1

def build_prompt(ticket, fewshot=False):
    examples = ""
    if fewshot:
        for i, ex in enumerate(FEWSHOT_EXAMPLES_V1, 1):
            examples += f"""
EXAMPLE {i}
INPUT:
{json.dumps(ex["input"], indent=2)}
OUTPUT:
{json.dumps(ex["output"], indent=2)}
"""

    return BASE_PROMPT_V1 + examples + "\nINPUT TICKET JSON:\n" + json.dumps(ticket, indent=2)
