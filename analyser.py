def count_nucleotides(sequence):
    sequence = sequence.upper()
    return {
        "A": sequence.count("A"),
        "T": sequence.count("T"),
        "G": sequence.count("G"),
        "C": sequence.count("C"),
    }

def gc_content(sequence):
    sequence = sequence.upper()
    gc = sequence.count("G") + sequence.count("C")
    return round((gc / len(sequence)) * 100, 2)

def transcribe_to_rna(sequence):
    return sequence.upper().replace("T", "U")

def analyse(sequence):
    print(f"\nSequence:          {sequence.upper()}")
    print(f"Length:            {len(sequence)} bases")
    print(f"Nucleotide counts: {count_nucleotides(sequence)}")
    print(f"GC content:        {gc_content(sequence)}%")
    print(f"RNA transcript:    {transcribe_to_rna(sequence)}")

analyse("ATGCTAGCTAGCTAGC")
