import sys


def read_preferences(filename, allow_shared_names=False):
    with open(filename) as file:
        lines = [line.strip() for line in file if line.strip()]

    if not lines or not lines[0].isascii() or not lines[0].isdigit():
        raise ValueError("The first non-blank line must be a positive integer n.")
    n = int(lines[0])
    if n <= 0:
        raise ValueError("n must be greater than zero.")
    if len(lines) - 1 != 2 * n:
        raise ValueError(f"Expected {2 * n} person lines, found {len(lines) - 1}.")

    people = [line.split() for line in lines[1:]]
    names = set()
    for index, person in enumerate(people):
        # The optional mode still rejects duplicates within either group.
        if allow_shared_names and index == n:
            names = set()
        name = person[0]
        if name in names:
            raise ValueError(f"Duplicate person name: {name}.")
        names.add(name)

    men = [person[0] for person in people[:n]]
    women = [person[0] for person in people[n:]]
    men_set = set(men)
    women_set = set(women)
    men_preferences = {}
    women_rankings = {}

    for person in people[:n]:
        name = person[0]
        preferences = person[1:]
        if len(preferences) != n or set(preferences) != women_set:
            raise ValueError(f"{name}'s list must contain each woman exactly once.")
        men_preferences[name] = preferences

    for person in people[n:]:
        name = person[0]
        preferences = person[1:]
        if len(preferences) != n or set(preferences) != men_set:
            raise ValueError(f"{name}'s list must contain each man exactly once.")
        women_rankings[name] = {}
        for rank, man in enumerate(preferences):
            women_rankings[name][man] = rank

    return lines, men, women, men_preferences, women_rankings


def gale_shapley(men, women, men_preferences, women_rankings):
    matches = {woman: None for woman in women}
    next_proposal = {man: 0 for man in men}
    unmatched = men[:]
    unmatched.reverse()

    while unmatched:
        man = unmatched.pop()
        woman = men_preferences[man][next_proposal[man]]
        next_proposal[man] += 1
        current_man = matches[woman]

        if current_man is None:
            matches[woman] = man
        elif women_rankings[woman][man] < women_rankings[woman][current_man]:
            matches[woman] = man
            unmatched.append(current_man)
        else:
            unmatched.append(man)

    return matches


def main():
    allow_shared_names = len(sys.argv) == 3 and sys.argv[2] == "--allow-shared-names"
    if len(sys.argv) != 2 and not allow_shared_names:
        print("Usage: python3 stable_matching.py input_file [--allow-shared-names]")
        return 1

    try:
        lines, men, women, men_preferences, women_rankings = read_preferences(
            sys.argv[1], allow_shared_names
        )
    except (OSError, ValueError, UnicodeError) as error:
        print(f"Error: {error}")
        return 1

    print("Input:")
    for line in lines:
        print(line)

    matches = gale_shapley(men, women, men_preferences, women_rankings)
    print("\nMatching:")
    for woman in women:
        print(matches[woman], woman)
    return 0


if __name__ == "__main__":
    sys.exit(main())
