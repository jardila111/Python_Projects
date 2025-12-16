# python
import re
from collections import Counter, defaultdict

def read_text():
    print("Paste or type the text. End input with an empty line:")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line == "":
            if lines:
                break
            else:
                continue
        lines.append(line)
    return "\n".join(lines)

def split_sentences(text):
    # split on sentence-ending punctuation followed by whitespace
    parts = re.split(r'(?<=[.!?])\s+', text.strip())
    return [p.strip() for p in parts if p.strip()]

def normalize_sentence(s):
    # remove surrounding quotes, collapse whitespace, lowercase for counting
    s = s.strip().strip('"\'“”')
    s = re.sub(r'\s+', ' ', s)
    return s

def word_count(s):
    # count word tokens (letters, digits, underscore)
    return len(re.findall(r'\b\w+\b', s))

def main():
    text = read_text()
    if not text:
        print("No text provided.")
        return

    try:
        n = int(input("Enter desired sentence word length (positive integer): ").strip())
        if n <= 0:
            raise ValueError
    except ValueError:
        print("Invalid number.")
        return

    sentences = split_sentences(text)
    if not sentences:
        print("No sentences found.")
        return

    counts = Counter()
    original_map = defaultdict(list)

    for s in sentences:
        norm = normalize_sentence(s)
        if word_count(norm) == n:
            key = norm.lower()
            counts[key] += 1
            if len(original_map[key]) < 5:  # store up to a few original variants
                original_map[key].append(norm)

    if not counts:
        print(f"No sentences with {n} words found.")
        return

    max_count = max(counts.values())
    most_common = [k for k, v in counts.items() if v == max_count]

    if len(most_common) == 1:
        key = most_common[0]
        original = original_map[key][0]
        print(f"Most frequent sentence ({max_count} times):\n{original}")
    else:
        print(f"{len(most_common)} sentences tie for most frequent ({max_count} times):")
        for key in most_common:
            print(f"- {original_map[key][0]}")

if __name__ == "__main__":
    main()# python
    import argparse
    import re
    from collections import Counter, defaultdict
    from pathlib import Path
    import sys

    def read_file(path_str):
        path = Path(path_str)
        if not path.exists():
            print(f"File not found: `{path}`")
            sys.exit(1)
        if not path.is_file():
            print(f"Not a file: `{path}`")
            sys.exit(1)
        try:
            return path.read_text(encoding="utf-8", errors="replace")
        except Exception as e:
            print(f"Failed to read `{path}`: {e}")
            sys.exit(1)

    def split_sentences(text):
        parts = re.split(r'(?<=[.!?])\s+', text.strip())
        return [p.strip() for p in parts if p.strip()]

    def normalize_sentence(s):
        s = s.strip().strip('"\'“”')
        s = re.sub(r'\s+', ' ', s)
        return s

    def word_count(s):
        return len(re.findall(r'\b\w+\b', s))

    def prompt_length():
        try:
            n = int(input("Enter desired sentence word length (positive integer): ").strip())
            if n <= 0:
                raise ValueError
            return n
        except Exception:
            print("Invalid number.")
            sys.exit(1)

    def main():
        parser = argparse.ArgumentParser(description="Find the most frequent sentence of a given word length in a text file.")
        parser.add_argument('path', help="path to the text file to analyze")
        parser.add_argument('-n', '--length', type=int, help="desired sentence word length (positive integer)")
        args = parser.parse_args()

        text = read_file(args.path)
        if not text:
            print("No text found in file.")
            sys.exit(1)

        n = args.length if args.length is not None else prompt_length()
        if n <= 0:
            print("Invalid number.")
            sys.exit(1)

        sentences = split_sentences(text)
        if not sentences:
            print("No sentences found.")
            sys.exit(0)

        counts = Counter()
        original_map = defaultdict(list)

        for s in sentences:
            norm = normalize_sentence(s)
            if word_count(norm) == n:
                key = norm.lower()
                counts[key] += 1
                if len(original_map[key]) < 5:
                    original_map[key].append(norm)

        if not counts:
            print(f"No sentences with {n} words found.")
            sys.exit(0)

        max_count = max(counts.values())
        most_common = [k for k, v in counts.items() if v == max_count]

        if len(most_common) == 1:
            key = most_common[0]
            original = original_map[key][0]
            print(f"Most frequent sentence ({max_count} times):\n{original}")
        else:
            print(f"{len(most_common)} sentences tie for most frequent ({max_count} times):")
            for key in most_common:
                print(f"- {original_map[key][0]}")

    if __name__ == "__main__":
        main()# python
        import argparse
        import re
        from collections import Counter, defaultdict
        from pathlib import Path
        import sys

        def read_file(path_str):
            path = Path(path_str)
            if not path.exists():
                print(f"File not found: `{path}`")
                sys.exit(1)
            if not path.is_file():
                print(f"Not a file: `{path}`")
                sys.exit(1)
            try:
                return path.read_text(encoding="utf-8", errors="replace")
            except Exception as e:
                print(f"Failed to read `{path}`: {e}")
                sys.exit(1)

        def split_sentences(text):
            parts = re.split(r'(?<=[.!?])\s+', text.strip())
            return [p.strip() for p in parts if p.strip()]

        def normalize_sentence(s):
            s = s.strip().strip('"\'“”')
            s = re.sub(r'\s+', ' ', s)
            return s

        def word_count(s):
            return len(re.findall(r'\b\w+\b', s))

        def prompt_length():
            try:
                n = int(input("Enter desired sentence word length (positive integer): ").strip())
                if n <= 0:
                    raise ValueError
                return n
            except Exception:
                print("Invalid number.")
                sys.exit(1)

        def main():
            parser = argparse.ArgumentParser(description="Find the most frequent sentence of a given word length in a text file.")
            parser.add_argument('path', help="path to the text file to analyze")
            parser.add_argument('-n', '--length', type=int, help="desired sentence word length (positive integer)")
            args = parser.parse_args()

            text = read_file(args.path)
            if not text:
                print("No text found in file.")
                sys.exit(1)

            n = args.length if args.length is not None else prompt_length()
            if n <= 0:
                print("Invalid number.")
                sys.exit(1)

            sentences = split_sentences(text)
            if not sentences:
                print("No sentences found.")
                sys.exit(0)

            counts = Counter()
            original_map = defaultdict(list)

            for s in sentences:
                norm = normalize_sentence(s)
                if word_count(norm) == n:
                    key = norm.lower()
                    counts[key] += 1
                    if len(original_map[key]) < 5:
                        original_map[key].append(norm)

            if not counts:
                print(f"No sentences with {n} words found.")
                sys.exit(0)

            max_count = max(counts.values())
            most_common = [k for k, v in counts.items() if v == max_count]

            if len(most_common) == 1:
                key = most_common[0]
                original = original_map[key][0]
                print(f"Most frequent sentence ({max_count} times):\n{original}")
            else:
                print(f"{len(most_common)} sentences tie for most frequent ({max_count} times):")
                for key in most_common:
                    print(f"- {original_map[key][0]}")

        if __name__ == "__main__":
            main()# python
            import re
            import sys
            from collections import Counter, defaultdict
            from pathlib import Path

            def read_file(path_str):
                p = Path(path_str)
                if not p.exists():
                    print(f"File not found: `{p}`")
                    sys.exit(1)
                if not p.is_file():
                    print(f"Not a file: `{p}`")
                    sys.exit(1)
                try:
                    return p.read_text(encoding="utf-8", errors="replace")
                except Exception as e:
                    print(f"Failed to read `{p}`: {e}")
                    sys.exit(1)

            def split_sentences(text):
                parts = re.split(r'(?<=[.!?])\s+', text.strip())
                return [p.strip() for p in parts if p.strip()]

            def normalize_sentence(s):
                s = s.strip().strip('"\'“”')
                s = re.sub(r'\s+', ' ', s)
                return s

            def word_count(s):
                return len(re.findall(r'\b\w+\b', s))

            def main():
                path = input("Enter path to the file to analyze: ").strip()
                if not path:
                    print("No file path provided.")
                    return
                text = read_file(path)
                if not text:
                    print("File is empty.")
                    return

                try:
                    n = int(input("Enter desired sentence word length (positive integer): ").strip())
                    if n <= 0:
                        raise ValueError
                except ValueError:
                    print("Invalid number.")
                    return

                sentences = split_sentences(text)
                if not sentences:
                    print("No sentences found.")
                    return

                counts = Counter()
                originals = defaultdict(list)

                for s in sentences:
                    norm = normalize_sentence(s)
                    if word_count(norm) == n:
                        key = norm.lower()
                        counts[key] += 1
                        if len(originals[key]) < 5:
                            originals[key].append(norm)

                if not counts:
                    print(f"No sentences with {n} words found.")
                    return

                max_count = max(counts.values())
                most_common = [k for k, v in counts.items() if v == max_count]

                if len(most_common) == 1:
                    key = most_common[0]
                    print(f"Most frequent sentence ({max_count} times):\n{originals[key][0]}")
                else:
                    print(f"{len(most_common)} sentences tie for most frequent ({max_count} times):")
                    for key in most_common:
                        print(f"- {originals[key][0]}")

            if __name__ == "__main__":
                main()# python
                import re
                import sys
                from collections import Counter, defaultdict
                from pathlib import Path

                def read_file(path_str):
                    p = Path(path_str)
                    if not p.exists():
                        print(f"File not found: `{p}`")
                        sys.exit(1)
                    if not p.is_file():
                        print(f"Not a file: `{p}`")
                        sys.exit(1)
                    try:
                        return p.read_text(encoding="utf-8", errors="replace")
                    except Exception as e:
                        print(f"Failed to read `{p}`: {e}")
                        sys.exit(1)

                def split_sentences(text):
                    parts = re.split(r'(?<=[.!?])\s+', text.strip())
                    return [p.strip() for p in parts if p.strip()]

                def normalize_sentence(s):
                    s = s.strip().strip('"\'“”')
                    s = re.sub(r'\s+', ' ', s)
                    return s

                def word_count(s):
                    return len(re.findall(r'\b\w+\b', s))

                def main():
                    path = input("Enter path to the file to analyze: ").strip()
                    if not path:
                        print("No file path provided.")
                        return
                    text = read_file(path)
                    if not text:
                        print("File is empty.")
                        return

                    try:
                        n = int(input("Enter desired sentence word length (positive integer): ").strip())
                        if n <= 0:
                            raise ValueError
                    except ValueError:
                        print("Invalid number.")
                        return

                    sentences = split_sentences(text)
                    if not sentences:
                        print("No sentences found.")
                        return

                    counts = Counter()
                    originals = defaultdict(list)

                    for s in sentences:
                        norm = normalize_sentence(s)
                        if word_count(norm) == n:
                            key = norm.lower()
                            counts[key] += 1
                            if len(originals[key]) < 5:
                                originals[key].append(norm)

                    if not counts:
                        print(f"No sentences with {n} words found.")
                        return

                    max_count = max(counts.values())
                    most_common = [k for k, v in counts.items() if v == max_count]

                    if len(most_common) == 1:
                        key = most_common[0]
                        print(f"Most frequent sentence ({max_count} times):\n{originals[key][0]}")
                    else:
                        print(f"{len(most_common)} sentences tie for most frequent ({max_count} times):")
                        for key in most_common:
                            print(f"- {originals[key][0]}")

                if __name__ == "__main__":
                    main()