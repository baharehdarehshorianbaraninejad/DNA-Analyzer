
def validate_dna(sequence):
    sequence = sequence.upper()
    valid_bases = {"A", "T", "G", "C"}
    return all(base in valid_bases for base in sequence)


def count_nucleotides(sequence):
    sequence = sequence.upper()
    return {
        "A": sequence.count("A"),
        "T": sequence.count("T"),
        "G": sequence.count("G"),
        "C": sequence.count("C")
    }


def calculate_gc_content(sequence):
    sequence = sequence.upper()

    if not validate_dna(sequence) or len(sequence) == 0:
        return None

    gc = sequence.count("G") + sequence.count("C")
    return round((gc / len(sequence)) * 100, 2)


def reverse_complement(sequence):
    sequence = sequence.upper()

    complement = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G"
    }

    if not validate_dna(sequence):
        return None

    return "".join(complement[base] for base in reversed(sequence))


dna = "ATGCAAAAGG"

if validate_dna(dna):
    print("DNA Sequence:", dna)
    print("Nucleotide Count:", count_nucleotides(dna))
    print("GC Content:", calculate_gc_content(dna), "%")
    print("Reverse Complement:", reverse_complement(dna))
else:
    print("Invalid DNA sequence")
