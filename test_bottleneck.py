from agents.bottleneck_detector import detect_bottlenecks


process = """
The employee onboarding process starts when HR receives a signed contract.

HR manually creates accounts in Active Directory, SAP and Office 365.
The IT team configures the laptop manually.
Managers approve access permissions through email.
Employees complete onboarding forms manually in PDF.

The average onboarding process takes 5 business days.
There are frequent delays due to missing approvals and repetitive manual tasks.
"""


result = detect_bottlenecks(process)

print(result)