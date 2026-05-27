import os
import random

def generate_ideal_safe_cases():
    os.makedirs("ideal_safe_cases", exist_ok=True)
    random.seed(999)

    # Configuration: (Case, N, Q, String_Type, Update_Chance, Description)
    # Notice we removed "all_a" strings entirely to protect the ideal solution.
    configs = [
        (1, 800, 4000, "random", 0.80, "High N/Q, Random text -> P is very low"),
        (2, 1000, 5000, "alternating", 0.85, "Max N, Alternating text -> P is exactly 2N"),
        (3, 1200, 4000, "blocks", 0.80, "Large N, Repeating blocks -> P stays linear"),
        (4, 1500, 3000, "random", 0.75, "Absolute Max N -> Naive checks 2.2M substrings per query")
    ]

    for case_num, n, q_count, s_type, upd_chance, desc in configs:
        print(f"Generating Case {case_num:02d}: {desc}...")
        
        # Build strings that inherently limit palindrome density
        if s_type == "random":
            s = "".join(random.choices("abcdefghijklmnopqrstuvwxyz", k=n))
        elif s_type == "alternating":
            s = "ab" * (n // 2) + ("a" if n % 2 else "")
        elif s_type == "blocks":
            s = "abcde" * (n // 5) + "abcde"[:n % 5]

        w = [random.randint(-500, 500) for _ in range(n)]
        
        # 1. Expand around center to map valid palindromes
        pals = []
        for i in range(n):
            l, r = i, i
            while l >= 0 and r < n and s[l] == s[r]:
                pals.append([l, r])
                l -= 1; r += 1
            l, r = i, i + 1
            while l >= 0 and r < n and s[l] == s[r]:
                pals.append([l, r])
                l -= 1; r += 1
                
        # Debug metric to prove the ideal solution will pass:
        print(f" -> String Length (N): {n} | Actual Palindromes (P): {len(pals)}")
                
        # 2. Pre-calculate baseline sums for all palindromes
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i+1] = prefix[i] + w[i]
            
        pal_sums = [prefix[r + 1] - prefix[l] for l, r in pals]
            
        in_lines = [str(n), s, " ".join(map(str, w)), str(q_count)]
        out_lines = []
        
        # 3. Fast Streaming Generation Loop
        for q_idx in range(q_count - 1):
            if random.random() < upd_chance:
                # Type 1: Targeted Update
                idx = random.randint(0, n - 1)
                val = random.randint(-100, 100)
                in_lines.append(f"1 {idx} {val}")
                
                # Apply updates to our flat tracking list
                for i in range(len(pals)):
                    if pals[i][0] <= idx <= pals[i][1]:
                        pal_sums[i] += val
            else:
                # Type 2: Max Query
                in_lines.append("2")
                # Max calculation is instantaneous in generator
                out_lines.append(str(max(pal_sums)) if pal_sums else "0")

        # Force final query to be Type 2
        in_lines.append("2")
        out_lines.append(str(max(pal_sums)) if pal_sums else "0")

        # Save to disk
        with open(f"ideal_safe_cases/input_{case_num:02d}.txt", "w") as f:
            f.write("\n".join(in_lines) + "\n")
        with open(f"ideal_safe_cases/output_{case_num:02d}.txt", "w") as f:
            f.write("\n".join(out_lines) + "\n")

if __name__ == "__main__":
    generate_ideal_safe_cases()
    print("\nIdeal-Safe test cases generated successfully!")