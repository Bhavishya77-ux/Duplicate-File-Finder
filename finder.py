import os #scans folder and files
import hashlib #generates file hash
def get_file_hash(filepath):
    hasher = hashlib.md5() #creates harsh object

    with open(filepath,'rb')as file:#open file in a n=binary mode
        content = file.read()
        hasher.update(content)

    return hasher.hexdigest()#retuens unique hash value
def find_duplicates(directory):
    hashes={}#dictonary to store hash value
    for root , dirs , files in os.walk(directory):#scans all folders
        for file in files:
            filepath=os.path.join(root , file)
            file_hash=get_file_hash(filepath)
            if file_hash in hashes:
                print("Duplicated found:")
                print(filepath,"==",hashes[file_hash])
            else:
                hashes[file_hash]= filepath
directory=input("Enter directory path:")
find_duplicates(directory)
