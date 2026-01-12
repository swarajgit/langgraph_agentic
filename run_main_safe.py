import sys
import types
import json
import importlib

# Mock groq module and Client to avoid external API calls
groq = types.ModuleType('groq')

class MockCompletions:
    def create(self, **kwargs):
        # return an object with .choices[0].message.content as JSON string
        content = json.dumps({"facts": ["Mock fact A", "Mock fact B"]})
        return types.SimpleNamespace(choices=[types.SimpleNamespace(message=types.SimpleNamespace(content=content))])

class MockClient:
    def __init__(self):
        self.chat = types.SimpleNamespace(completions=MockCompletions())

groq.Client = MockClient
sys.modules['groq'] = groq

# Mock research_prompts module
rp = types.ModuleType('research_prompts')
rp.RESEARCH_PROMPT = "Research: {}"
sys.modules['research_prompts'] = rp

# Mock State module with a simple TypedDict
state_mod = types.ModuleType('State')
from typing import TypedDict, List, Any, Dict
class State(TypedDict):
    question: str
    facts: List[str]
    conflict: bool
    choosen_fact: Any
    trace: List[Dict[str, str]]
    answer: str
state_mod.State = State
sys.modules['State'] = state_mod

# Import and run research_agent.main()
try:
    ra = importlib.import_module('research_agent')
except Exception as e:
    print('Failed to import research_agent:', e)
    raise

if hasattr(ra, 'main'):
    try:
        ra.main()
    except Exception as e:
        print('Error while running main():', e)
        raise
else:
    print('research_agent has no main()')
