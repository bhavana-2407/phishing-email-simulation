import time

def run_simulation():
    print("=" * 60)
    print("   CYBERSECURITY LAB 3: PHISHING SIMULATION & ASSESSMENT   ")
    print("=" * 60)
    print("Scenario: You receive an urgent email in your inbox.\n")
    
    print("-" * 50)
    print("From: security-update@micros0ft-security-alert.com")
    print("To: employee@company.com")
    print("Subject: URGENT: Your password expires in 10 minutes!")
    print("-" * 50)
    print("Dear User,\n")
    print("We detected unauthorized login attempts on your account from abroad.")
    print("To prevent immediate account suspension, you must verify your identity.")
    print("Please click the link below to reset your credentials immediately:\n")
    print("👉 http://micros0ft-update-portal.net\n")
    print("Thank you,\nGlobal IT Support Desk")
    print("-" * 50)
    
    input("\nPress ENTER to begin analyzing this email...")
    
    score = 0
    questions = [
        {
            "q": "\n1. Look closely at the Sender's Email Address. Is it legitimate?",
            "choices": "\n[A] Yes, it says 'microsoft'.\n[B] No, it uses a lookalike domain with a zero ('micros0ft') instead of an 'o'.",
            "correct": "B",
            "weight": "Lookalike Domain Spoofing"
        },
        {
            "q": "\n2. Evaluate the tone and language used in the email payload. What stands out?",
            "choices": "\n[A] It creates artificial urgency and panic (e.g., 'expires in 10 minutes').\n[B] It is a standard, relaxed internal company announcement.",
            "correct": "A",
            "weight": "Psychological Urgency Trigger"
        },
        {
            "q": "\n3. Look at the login hyperlink provided. Is it safe to click?",
            "choices": "\n[A] No, it uses insecure HTTP instead of HTTPS and points to a fake domain.\n[B] Yes, it contains 'secure/login' so it is completely encrypted.",
            "correct": "A",
            "weight": "Insecure/Suspicious URL Structure"
        },
        {
            "q": "\n4. Examine the greeting ('Dear User'). What type of red flag is this?",
            "choices": "\n[A] A highly tailored spear-phishing greeting aimed directly at me.\n[B] A generic greeting common in mass, un-targeted phishing campaigns.",
            "correct": "B",
            "weight": "Generic/Impersonal Salutation"
        }
    ]
    
    missed_indicators = []
    
    for item in questions:
        print(item["q"])
        print(item["choices"])
        answer = input("Your Choice (A or B): ").strip().upper()
        
        while answer not in ['A', 'B']:
            answer = input("Invalid input. Please enter A or B: ").strip().upper()
            
        if answer == item["correct"]:
            print("✅ Correct! You spotted the indicator.")
            score += 1
        else:
            print("❌ Incorrect! You missed a critical phishing indicator.")
            missed_indicators.append(item["weight"])
        time.sleep(0.5)
            
    total_q = len(questions)
    vulnerability_rate = ((total_q - score) / total_q) * 100
    
    print("\n" + "="*20 + " SIMULATION METRICS " + "="*20)
    print(f"Total Indicators Evaluated : {total_q}")
    print(f"Correctly Identified       : {score}")
    print(f"User Vulnerability Rate    : {vulnerability_rate:.1f}%")
    
    print("\n" + "="*20 + " THREAT ASSESSMENT " + "="*20)
    if vulnerability_rate == 0:
        print("🛡️ Security Status: EXCELLENT. Minimal risk of successful social engineering.")
    elif vulnerability_rate <= 50:
        print("⚠️ Security Status: MODERATE RISK. Susceptible to advanced obfuscation tactics.")
    else:
        print("🚨 Security Status: HIGH RISK. Immediate security awareness intervention required.")
        
    if missed_indicators:
        print("\nVulnerability Blindspots to address:")
        for indicator in missed_indicators:
            print(f" - {indicator}")

if __name__ == "__main__":
    run_simulation()
