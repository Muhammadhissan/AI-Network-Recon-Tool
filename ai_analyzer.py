from groq import Groq
import os

client = Groq(api_key=os.environ["GROQ_API_KEY"])

def analyze_results(scan_data, target):
    """
    Sends scan results to Groq (Llama 3.1) and returns a plain-language security summary.
    """
    prompt = f"""You are a cybersecurity assistant. A network scan was run on target: {target}

Here are the raw scan results (open ports, services, versions):
{scan_data}

Please:
1. Summarize what was found in plain, simple language for someone learning cybersecurity.
2. Flag any open ports or service versions that could be a security risk (e.g. outdated software, commonly exploited services).
3. Keep the explanation clear and beginner-friendly.
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1000
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    from scanner import scan_target

    target = input("Enter IP or domain to scan: ")
    scan_data = scan_target(target)
    print("\n--- Raw Scan Data ---")
    print(scan_data)

    print("\n--- AI Explanation ---")
    explanation = analyze_results(scan_data, target)
    print(explanation)