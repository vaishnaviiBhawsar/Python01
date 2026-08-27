def calculate_gc_content(dna):
    gc = dna.count("G") + dna.count("C")

    return (gc / len(dna)) * 100