def grep(pattern, flags, files):
    flag_set = set(flags.split())
    line_numbers = "-n" in flag_set
    files_only = "-l" in flag_set
    case_insensitive = "-i" in flag_set
    invert = "-v" in flag_set
    whole_line = "-x" in flag_set

    multiple_files = len(files) > 1
    needle = pattern.lower() if case_insensitive else pattern
    results = []

    for filename in files:
        file_matched = False

        with open(filename, encoding = "utf-8") as handle:
            for line_num, raw_line in enumerate(handle, start=1):
                line = raw_line.rstrip("\n")
                haystack = line.lower() if case_insensitive else line

                matched = (haystack == needle) if whole_line else (needle in haystack)
                if invert:
                    matched = not matched
                if not matched:
                    continue

                file_matched = True
                if files_only:
                    break

                prefix = ""
                if multiple_files:
                    prefix += f"{filename}:"
                if line_numbers:
                    prefix += f"{line_num}:"

                results.append(f"{prefix}{line}\n")

            if files_only and file_matched:
                results.append(f"{filename}\n")

    return "".join(results)
