from agents.process_analyzer import analyze_process
from agents.bottleneck_detector import detect_bottlenecks
from agents.automation_advisor import suggest_automations


def run_analysis(process_text):

    print("STARTING ANALYSIS")

    process_analysis = analyze_process(process_text)

    print("PROCESS ANALYSIS DONE")

    bottleneck_analysis = detect_bottlenecks(process_text)

    print("BOTTLENECK ANALYSIS DONE")

    automation_analysis = suggest_automations(process_text)

    print("AUTOMATION ANALYSIS DONE")

    results = {
        "process_analysis": process_analysis,
        "bottleneck_analysis": bottleneck_analysis,
        "automation_analysis": automation_analysis
    }

    print(results)

    return results