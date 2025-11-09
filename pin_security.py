import sys
from math import comb, factorial

def calculate_possibilities(length, distinct_chars, pattern):
    ways_to_choose_chars = comb(10, distinct_chars)
    numerator = factorial(length)
    denominator = 1

    for freq in pattern:
        denominator *= factorial(freq)

    arrangements = numerator // denominator
    return ways_to_choose_chars * arrangements

def find_optimal_password(length):
    max_possibilities = 0
    best_composition = None

    for distinct_chars in range(1, min(length + 1, 11)):
        patterns = generate_patterns(length, distinct_chars)
        
        for pattern in patterns:
            possibilities = calculate_possibilities(length, distinct_chars, pattern)
            if possibilities > max_possibilities:
                max_possibilities = possibilities
                best_composition = (distinct_chars, pattern)
    
    return best_composition, max_possibilities

def generate_patterns(total, num_parts):
    if num_parts == 1:
        yield [total]
        return
    
    for i in range(1, total - num_parts + 2):
        for rest in generate_patterns(total - i, num_parts - 1):
            yield [i] + rest

def describe_composition(distinct_chars, pattern):
    pattern_sorted = sorted(pattern, reverse=True)

    if len(set(pattern)) == 1:
        return f"{distinct_chars} distinct digits, each used {pattern[0]} time(s)"

    freq_counts = {}
    for freq in pattern_sorted:
        if freq not in freq_counts:
            freq_counts[freq] = 0
        freq_counts[freq] += 1

    parts = []
    for freq, count in sorted(freq_counts.items(), reverse=True):
        if count == 1:
            parts.append(f"\n\t-1 character used {freq} time(s)")
        else:
            parts.append(f"\n\t-{count} digits used {freq} time(s) each")
    
    return f"{distinct_chars} distinct digits: " + ", ".join(parts)

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 password_analyzer.py <length>")
        print("Example: python3 password_analyzer.py 4")
        sys.exit(1)
    
    try:
        length = int(sys.argv[1])
        if length < 1 or length > 20:
            print("Error: Length must be from 1 to 20")
            sys.exit(1)
    except ValueError:
        print("Error: Please provide a valid integer")
        sys.exit(1)
    
    composition, possibilities = find_optimal_password(length)
    distinct_chars, pattern = composition
    
    description = describe_composition(distinct_chars, pattern)
    
    print(f"Optimal password composition for {length} digits:")
    print(f"{description}")
    print(f"Number of possibilities: {possibilities:,}")

if __name__ == "__main__":
    main()