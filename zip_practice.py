import zipfile

with zipfile.ZipFile("notes.zip", "r") as z:
    z.extractall("extracted)")
    
print("Done!  Check the extracted folder.")