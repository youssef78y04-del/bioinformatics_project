"""
FASTQ Parser Module
====================
Parses FASTQ (.fastq.gz) files using BioPython.
"""

from collections import namedtuple
from pathlib import Path
from Bio import SeqIO
import gzip
import sys

# تمثيل كل read
FastqRead = namedtuple("FastqRead", ["id", "sequence", "quality_scores"])


def parse_fastq(filepath):
    """
    Generator يقرأ FASTQ (مضغوط .gz)
    """
    filepath = Path(filepath)

    if not filepath.exists():
        raise FileNotFoundError(f"FASTQ file not found: {filepath}")

    # ✅ قراءة ملفات gzip
    with gzip.open(filepath, "rt") as handle:
        for record in SeqIO.parse(handle, "fastq"):
            yield FastqRead(
                id=record.id,
                sequence=str(record.seq),
                quality_scores=record.letter_annotations["phred_quality"],
            )


def count_reads(filepath):
    """
    يحسب عدد reads
    """
    return sum(1 for _ in parse_fastq(filepath))


def get_read_lengths(filepath):
    """
    يرجع أطوال الـ reads
    """
    return [len(read.sequence) for read in parse_fastq(filepath)]


def get_average_quality(filepath):
    """
    يحسب متوسط الجودة
    """
    qualities = []

    for read in parse_fastq(filepath):
        if len(read.quality_scores) > 0:
            qualities.append(
                sum(read.quality_scores) / len(read.quality_scores)
            )

    return sum(qualities) / len(qualities) if qualities else 0


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage: python fastq_parser.py <fastq_file>")
        sys.exit(1)

    fq_path = sys.argv[1]

    print(f"\nParsing: {Path(fq_path).name}\n")

    total = 0

    for read in parse_fastq(fq_path):
        total += 1

        if total <= 3:
            avg_qual = sum(read.quality_scores) / len(read.quality_scores)

            print(f"Read {total}: {read.id}")
            print(f"  Length: {len(read.sequence)}")
            print(f"  Avg Quality: {avg_qual:.2f}\n")

    print(f"Total reads: {total}")

    lengths = get_read_lengths(fq_path)
    if lengths:
        print(f"Average read length: {sum(lengths)/len(lengths):.2f}")

    avg_quality = get_average_quality(fq_path)
    print(f"Average quality score: {avg_quality:.2f}")