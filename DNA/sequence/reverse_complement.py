from sequence.complement import get_complement

def get_reverse_complement(dna):
    complement = get_complement(dna)

    return complement[::-1]