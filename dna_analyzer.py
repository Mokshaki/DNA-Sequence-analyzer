dna = input("Enter DNA sequence:").upper()

A = dna.count('A')
T = dna.count('T')
G = dna.count('G')
C = dna.count('C')

print("A:",A)
print("T:",T)
print("G:",G)
print("C:",C)

total=len(dna)

print("A %:",(A/total)*100)
print("T %:",(T/total)*100)
print("G %:",(G/total)*100)
print("C %:",(C/total)*100)

valid = set("ATGC")

for base in dna:
    if base not in valid:
        print("Invalid DNA sequence!")
        exit()

print("A %:",round((A/total)*100, 2))
print("T %:",round((T/total)*100, 2))
print("G %:",round((G/total)*100, 2))
print("C %:",round((C/total)*100, 2))

     
