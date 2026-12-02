from Regex import Regex
from os import listdir
from os.path import isfile, isdir, abspath

classique   = r"\d{8}_[a-zA-Z0-9]+(?:-[a-zA-Z0-9]+){0,3}_(\d{2}|Final|Draft)\.[a-zA-Z0-9]+"
images      = r"^\d{8}_[a-zA-Z0-9]+(?:-[a-zA-Z0-9]+){0,3}_(\d{3})\.(png|jpg|jpeg|gif|svg|webp|tiff)$"
archives    = r"^\d{8}_[a-zA-Z0-9]+(?:-[a-zA-Z0-9]+){0,3}_(\d{2}|Final|Draft)(\.[a-zA-Z0-9]+){1,2}$"
directory   = r"^\d{8}_[a-zA-Z0-9]+(?:-[a-zA-Z0-9]+){0,3}$"

GenericRegex    = Regex(classique)
MediaRegex      = Regex(images) 
ArchiveRegex    = Regex(archives)
DirectoryRegex  = Regex(directory)

print(GenericRegex)
print(MediaRegex)
print(ArchiveRegex)
print(DirectoryRegex)

all_dir = listdir("./")

for element in all_dir:
    
    if isfile(element):
        print("Element {} is a file".format(abspath(element)))
    else:
        print("Element {} is a directory".format(abspath(element)))

if __name__ == "__main__":
    print("Rien !")


def DeepDive(input):
    
    content = listdir(input)
    
    for element in content:
        if isdir(element):
            DeepDive(abspath(element))
        else:
            print("Element {} is a file".format(element))

DeepDive("./")