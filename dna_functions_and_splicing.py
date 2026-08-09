# a. Function to check if the DNA sequence is valid
def is_valid_dna(sequence):
    valid_bases = {'A', 'T', 'G', 'C'}
    
    for base in sequence:
        if base not in valid_bases:
            return False
    return True

# b. Function to calculate Hamming distance
def hamming_distance(seq1, seq2):
    if len(seq1) != len(seq2):
        return "Error: Sequences must be of the same length"

    distance = 0

    L = len(seq1)
    for i in range(L):
        if seq1[i] != seq2[i]:
            distance += 1
    return distance

# c. Function to determine if a mutation is a transition or transversion
def mutation_type(seq1, seq2, position):
    if position < 0 or position >= len(seq1) or position >= len(seq2):
        return "Error: Invalid position"

    base1 = seq1[position-1]
    base2 = seq2[position-1]
    
    purines = ['A', 'G']
    pyrimidines = ['C', 'T']
    
    if base1 == base2:
        return "No mutation"
    
    if (base1 in purines and base2 in purines) or (base1 in pyrimidines and base2 in pyrimidines):
        return "Transition"
    
    return "Transversion"

# a. Test the is_valid_dna function
sequence = "ATCGGCTA"
print(is_valid_dna(sequence))  # Output: True

# b. Test the hamming_distance function
seq1 = "CTACGCGAACCCTAGATAGCACGAGATAGA"
seq2 = "CTACGTGATCCGTAGAGAGCCCGCGATTGA"
print(hamming_distance(seq1, seq2))

# c. Test the mutation_type function
position=6
print(mutation_type(seq1, seq2,position))


#Q2
#1
dnaseq = """tttgttttagtcttgccgtaacactagtagtgacaggctgaacaacaaatctgatag
ttggccccagcgcggtaccagtgtcagagcacggcattggaaatctgacaatattccgggccatgttg
ctcgacatctccaataacgatatttttagacggaagggagcagtgtaccgtcaatcgcagtatccgatt
accataccacaagagtgcgttgatactcctatatgcgttctattcaacacgacccagttgagtttgagta
tcccaccacctttgctctgtgcaatgccggacccagtcgtccgaaatctgttagggaccttgatggtacc
gagtccagacgaatacatggtcccgtaaacacattccgcaaggcaactagccgcgcgatcgctagctggcc
gacatcgtctttcgctccacctcggagtataataacccatggcgtcagtgaggctccggtacctgtaggtg
aatctactggctagagggtagact"""

upperdna = dnaseq.upper();
print(upperdna)

#2
#A->G, G->A, T->C, C->T

#change A->G
temp1 = upperdna.replace('A', 'X')
temp2 = temp1.replace('G', 'A')
temp3 = temp2.replace('X', 'G')

#change C->T
temp4 = temp3.replace('C', 'X')
temp5 = temp4.replace('T', 'C')
compliment_dna = temp5.replace('X', 'T')
print("Complimentary DNA: ",compliment_dna)

#3
RNA = compliment_dna.replace('T','U')
print("RNA : ",RNA)

#4
exon1 = RNA[:63]
exon2 = RNA[91:]
intron = RNA[63:91]

print(exon1)
print(exon2)

Splicing = exon1+exon2

print("The splicing DNA is :",Splicing)

#5
codontable = {
	"UUU":'F',"UUC":'F',"UUA":'L',"UUG":'L',"UCU":'S',"UCC":'S',"UCA":'S',"UCG":'S',
	"UAU":'S',"UAC":'Y',"UAA":'Stop',"UAG":'Stop',"UGU":'C',"UGC":'C',"UGA":'Stop',"UGG":'W',
	"CUU":'L',"CUC":'L',"CUA":'L',"CUG":'L',"CCU":'P',"CCC":'P',"CCA":'P',"CCG":'P',
	"CAU":'H',"CAC":'H',"CAA":'Q',"CAG":'Q',"CGU":'R',"CGC":'R',"CGA":'R',"CGG":'R',
	"AUU":'I',"AUC":'I',"AUA":'I',"AUG":'M',"ACU":'I',"ACC":'I',"ACA":'I',"ACG":'M',
	"AAU":'N',"AAC":'N',"AAA":'K',"AAG":'K',"AGU":'S',"AGC":'S',"AGA":'R',"AGG":'R',
	"GUU":'V',"GUC":'V',"GUA":'V',"GUG":'V',"GCU":'V',"GCC":'V',"GCA":'V',"GCG":'V',
	"GAU":'D',"GAC":'D',"GAA":'E',"GAG":'E',"GGU":'G',"GGC":'G',"GGA":'G',"GGG":'G',}

output=""
for i in range(len(RNA)):
    codon=codontable[RNA[i:i+3]]
    if codon=="Stop":
        break
    else:
        output=output+codon

print("Protein seq: ",output)
