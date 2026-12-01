CS526 Homework 7

Use the Homework7 folder on the main branch. Run the commands below from
inside Homework7. All programs use Python 3 and need no extra packages.
After placing this folder in the root of the existing Git repository,
commit it on main. Do not also create a Homework7 branch.
From the repository root:
git add Homework7
git commit -m "Complete Homework 7"
git push origin main
Submit the repository link through Blackboard.

Problem 1 - Merge Sort, Quick Sort, and Insertion Sort

Merge sort splits the list into halves until each piece has at most one
value. It merges two sorted halves by comparing their front values and
taking the smaller one, then copies any values left over.

Quick sort uses the last value in each section as its pivot. Partitioning
moves values less than or equal to the pivot to the left, then puts the
pivot in its final position. The two remaining sections are sorted
recursively.

Insertion sort keeps the left part of the list sorted. For each new value,
it shifts larger values one place right and inserts the value in the gap.

Commands:
python3 merge_sort.py inputs/small.txt
python3 merge_sort.py inputs/medium.txt
python3 merge_sort.py inputs/large.txt
python3 quick_sort.py inputs/small.txt
python3 quick_sort.py inputs/medium.txt
python3 quick_sort.py inputs/large.txt
python3 insertion_sort.py inputs/small.txt
python3 insertion_sort.py inputs/medium.txt
python3 insertion_sort.py inputs/large.txt

The three input files contain 15, 50, and 500 integers. They include
negative numbers and repeated values. Each run prints every input value
in its original order, followed by every sorted value.

Problem 2 - LSD Radix Sort

I use base 10. Radix sort starts with the ones digit, then the tens digit,
and continues through the largest value's highest digit. Each pass uses
my counting sort: count the digits, calculate cumulative counts, then
place values in a new list from right to left.

The digit sort must be stable. Values with the same current digit must
keep their previous order so that earlier passes on lower digits still
count. For example, sorting 12 and 11 by ones puts 11 before 12; the tens
pass must keep that order because both have the tens digit 1.

Commands:
python3 radix_sort.py inputs/radix_small.txt
python3 radix_sort.py inputs/radix_medium.txt
python3 radix_sort.py inputs/radix_large.txt

These files contain 15, 50, and 500 non-negative integers. They include
zero, repeated values, and values with different numbers of digits.

Research source: UC Berkeley, CS 61BL, Lab 22: Counting Sorts,
https://cs61bl.org/labs/lab22/
The radix sort section explains digit passes and why stability matters.

Problem 3 - Stable Matching

Men's preferences are stored in a dictionary of lists in preference order.
Each woman's rankings are stored in a dictionary that maps a man's name
to his rank; smaller ranks mean better choices. The matches dictionary
maps each woman to her current partner, or None if she is unmatched.
A list holds unmatched men and is used as a stack. A separate dictionary
stores each man's next proposal index, so he never proposes twice to
the same woman.

Each free man proposes to his next choice. An unmatched woman accepts.
A matched woman switches only if she prefers the new man. A rejected or
displaced man goes back on the unmatched list.

The result is stable because any woman a man prefers to his final partner
has already rejected him or replaced him with someone she prefers.
Women only trade up, so she cannot prefer him to her final partner.
Therefore, no unmatched pair would both prefer each other. Since men
propose in preference order, this is the men-optimal stable matching.

Input validation checks n, the person count, duplicate person names, and
whether each preference list contains every opposite-group person once.
Errors print a message and stop without a traceback. Blank lines are ignored.

Commands and supplied-file results:
python3 stable_matching.py inputs/marraige_ten.txt
python3 stable_matching.py inputs/marriage_hundred.txt
python3 stable_matching.py inputs/marraige_thousand.txt
python3 stable_matching.py inputs/badInput.txt

There is a conflict between the supplied files and the uniqueness rule.
The hundred file has Leslie in both groups. The thousand file has 80 names
shared across the two groups. With the strict default, both files print a
duplicate-name error, as required by the written rule.

To also run these unchanged supplied files and compare their matches with
the supplied answers, use this optional mode:
python3 stable_matching.py inputs/marriage_hundred.txt --allow-shared-names > outputs/marriage_hundred_output.txt
python3 stable_matching.py inputs/marraige_thousand.txt --allow-shared-names > outputs/marraige_thousand_output.txt

This mode treats a man and a woman with the same name as separate people.
Names must still be unique within each group. All other checks stay active.

The ten file and both optional-mode runs match every supplied answer in
the women's input order: 10, 100, and 1,000 couples. I also checked that no
blocking pair exists. badInput.txt prints:
Error: Expected 20 person lines, found 23.

The screenshots include both strict errors and the optional-mode results.
The 500-value sorting runs use these commands to save the full output:
python3 merge_sort.py inputs/large.txt > outputs/merge_sort_large.txt
python3 quick_sort.py inputs/large.txt > outputs/quick_sort_large.txt
python3 insertion_sort.py inputs/large.txt > outputs/insertion_sort_large.txt
python3 radix_sort.py inputs/radix_large.txt > outputs/radix_sort_large.txt

Output files and screenshots

outputs/ contains the complete output of each run, including the full
input and all couples for the matching runs. answers/ contains the supplied
answer files used for comparison. screenshots/ contains terminal captures
of the runs. Large outputs are saved first, then their start and end are
shown in the terminal. No values are removed from the output files.
