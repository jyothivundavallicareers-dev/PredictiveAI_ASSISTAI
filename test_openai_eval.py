import os
import json
from dotenv import load_dotenv

load_dotenv()

from openai import OpenAI

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

# Quick test prompt
test_prompt = """You are an expert AI evaluator. Respond in this EXACT JSON format:

{
  "semantic_correctness": {"value": 85, "explanation": "matches ticket content"},
  "reasoning_quality": {"value": 75, "explanation": "good reasoning"},
  "matches_ground_truth": true,
  "is_reasonable_alternative": false,
  "confidence_calibration": {"value": 80, "explanation": "confident"},
  "overall_eval_score": 80,
  "notes": "test"
}"""

print("Sending test prompt to GPT-4o...")
response = client.chat.completions.create(
    model='gpt-4o',
    messages=[{
        'role': 'system',
        'content': 'You are an expert evaluator. Always respond with valid JSON.'
    },
    {
        'role': 'user',
        'content': test_prompt
    }],
    temperature=0.5,
    max_tokens=300
)

print("\n✅ Raw response from GPT-4o:")
print(response.choices[0].message.content)

print("\n🔍 Attempting to parse as JSON...")
try:
    parsed = json.loads(response.choices[0].message.content)
    print("✅ Successfully parsed JSON!")
    print(f"Overall score: {parsed.get('overall_eval_score')}")
except json.JSONDecodeError as e:
    print(f"❌ JSON parse error: {e}")
