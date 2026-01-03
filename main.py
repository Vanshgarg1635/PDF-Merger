from PyPDF2 import PdfWriter


# You’re creating an object merger which will be used to store and write the combined content.
merger = PdfWriter()

pdfs=[]

n= int(input("how many pdfs do you want ot merge?\n "))

for i in range (0,n):
    name= input(f"enter the name of {i+1} pdf: ")
    pdfs.append(name)

for pdf in pdfs:
    merger.append(pdf)

merger.write("merger-pdf.pdf")
merger.close()