# Phishing Email Simulation Tool

This cybersecurity project implements a controlled simulation environment designed to evaluate social engineering awareness and compute threat telemetry metrics.

## 🛠️ Features
- **Attack Pattern Simulation:** Evaluates common vectors including lookalike domains, generic greetings, and credential harvesting hyperlinks.
- **Telemetry Tracking:** Monitors user input choices to calculate security awareness scores.
- **Risk Assessment Metrics:** Generates an automated User Vulnerability Rate percentage based on missed indicators.

## 📊 Performance & Telemetry Results
The following simulation benchmarks were recorded during testing on the target environment:

- **Total Indicators Evaluated:** 4
- **Correctly Identified Indicators:** 4
- **User Vulnerability Rate:** 0.0%
- **System Security Status:** EXCELLENT (Minimal risk of successful social engineering)

## 🧠 Strategic Mitigation Recommendations
1. **DMARC/SPF/DKIM:** Deploy rigid server-side alignment policies to filter inbound domain spoofing attempts automatically.
2. **Security Awareness Protocols:** Implement continuous training focusing on URL structure inspection and organizational verification norms.
