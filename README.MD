# AI Video Hook & Script Retention Analyzer

def analyze_hook(script_text):
    power_words = ["secret", "how", "why", "stop", "mistake", "free", "fast", "ai", "hack", "top"]
    words = script_text.lower().split()
    word_count = len(words)
    
    # Power words check
    matched_words = [word.strip(".,!?") for word in words if word.strip(".,!?") in power_words]
    
    score = 50
    if 5 <= word_count <= 15:
        score += 25  # Ideal short hook length
    if len(matched_words) > 0:
        score += len(matched_words) * 10
    if "?" in script_text or "!" in script_text:
        score += 10

    score = min(score, 100)  # Cap score at 100

    print("\n--- AI Hook Analysis Report ---")
    print(f"Total Words: {word_count}")
    print(f"High-Retention Trigger Words Found: {matched_words if matched_words else 'None'}")
    print(f"Estimated Retention Score: {score}/100")

    if score >= 80:
        print("Verdict: Strong Viral Potential! Ready for YouTube Shorts/Reels.")
    elif score >= 60:
        print("Verdict: Good hook, try adding a stronger curiosity trigger.")
    else:
        print("Verdict: Weak hook. Shorten it to under 15 words and add a strong hook word.")

if __name__ == "__main__":
    sample_hook = input("Apna video intro/hook likhein: ")
    analyze_hook(sample_hook)
