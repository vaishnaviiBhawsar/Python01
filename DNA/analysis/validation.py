def is_valid_dna(dna):
    valid = ['A', 'T', 'G', 'C']

    for nucleotide in dna:
        if nucleotide not in valid:
            return False

    return True