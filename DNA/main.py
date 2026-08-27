from analysis.nucleotide_count import count_nucleotides
from analysis.gc_content import calculate_gc_content
from analysis.validation import is_valid_dna

from sequence.complement import get_complement
from sequence.reverse_complement import get_reverse_complement
from sequence.transcription import transcribe_dna


dna = input("Enter DNA Sequence: ").upper()

if not is_valid_dna(dna):
    print("Invalid DNA Sequence!")
    exit()

while True:
    print("\n===== DNA SEQUENCE ANALYZER =====")
    print("1. Count Nucleotides")
    print("2. Calculate GC Content")
    print("3. Complement Sequence")
    print("4. Reverse Complement")
    print("5. DNA to RNA Transcription")
    print("6. Sequence Length")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        counts = count_nucleotides(dna)

        print("\nNucleotide Counts")
        for key, value in counts.items():
            print(key, ":", value)

    elif choice == "2":
        gc = calculate_gc_content(dna)

        print("\nGC Content =", round(gc, 2), "%")

    elif choice == "3":
        print("\nComplement Sequence:")
        print(get_complement(dna))

    elif choice == "4":
        print("\nReverse Complement:")
        print(get_reverse_complement(dna))

    elif choice == "5":
        print("\nRNA Sequence:")
        print(transcribe_dna(dna))

    elif choice == "6":
        print("\nSequence Length =", len(dna))

    elif choice == "7":
        print("Thank you for using DNA Sequence Analyzer.")
        break

    else:
        print("Invalid Choice!")