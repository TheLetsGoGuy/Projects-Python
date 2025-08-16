from collections import defaultdict

def count_words_in_file(filename):
    word_counts = defaultdict(int)

    try:
        with open(filename, 'r') as file:
            for line in file:
                words = line.lower().split()
                words = [word.strip(".,!?;:\"'()[]{}") for word in words]
                
                for word in words:
                    if word:
                        word_counts[word] += 1

        print(f"\nWord counts in '{filename}':")
        for word in sorted(word_counts):
            print(f"{word}: {word_counts[word]}")

    except FileNotFoundError:
        print(f"File '{filename}' not found.")
    except Exception as e:
        print("An error occurred:", e)

filename = input("Enter the filename (with extension): ")
count_words_in_file(filename)