from agents.process_analyzer import analyze_process


process = """
The purchase approval process requires:
- employee request
- manager approval
- finance approval
- legal validation
- manual email confirmation

Average completion time is 7 days.
"""


result = analyze_process(process)

print(result)