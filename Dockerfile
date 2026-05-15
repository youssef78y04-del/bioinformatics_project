FROM ubuntu:24.04

RUN apt update && apt install -y \
    fastqc \
    fastp \
    multiqc \
    sra-toolkit

WORKDIR /app