def get_complement(dna):
    complement = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G"
    }

    result = ""

    for nucleotide in dna:
        result += complement[nucleotide]

    return result