# AI Video Hook Analyzer
# Author: Manish Sagore

def analyze_hook(hook):
    """Hook ko score deta hai 0-100 ke beech"""
    score = 0
    tips = []

    # 1. Length Check
    words = len(hook.split())
    if 5 <= words <= 12:
        score += 25
    else:
        tips.append("Hook ko 5-12 words me rakho, zyada lamba hai.")

    # 2. Curiosity Words Check
    curiosity_words = ["kaise", "kyu", "secret", "galti", "kya", "kabhi", "mat", "raaz", "how", "why", "secret", "mistake"]
    if any(word in hook.lower() for word in curiosity_words):
        score += 25
    else:
        tips.append("Curiosity word add karo jaise - Kaise, Secret, Galti, Kyu")

    # 3. Number Check
    if any(char.isdigit() for char in hook):
        score += 25
    else:
        tips.append("Number add karo jaise - 3 Galtiya, 5 Tarike")

    # 4. Question / Exclamation Check
    if "?" in hook or "!" in hook:
        score += 25
    else:
        tips.append("Aakhir me ? ya ! lagao")

    return score, tips

def main():
    print("=== AI Video Hook Analyzer ===")
    hook = input("Apna Hook likho: ")

    score, tips = analyze_hook(hook)

    print(f"\nTumhara Hook Score: {score}/100")

    if score >= 75:
        print("Result: 🔥 Viral Hook hai!")
    elif score >= 50:
        print("Result: 👍 Achha hai, thoda aur sudhar sakta hai")
    else:
        print("Result: 👎 Kamzor hai, sudharo")

    print("\n--- Sudhar ke liye Tips ---")
    for tip in tips:
        print(f"- {tip}")

    if not tips:
        print("Perfect Hook hai bhai!")

if __name__ == "__main__":
    main()
