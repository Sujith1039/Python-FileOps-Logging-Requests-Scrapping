import os
import sys
import json
import shutil

def copy_func(source,dest):
    for root, dirs, files in os.walk(source):
        length=len(files)
        for file in files:
            if file.endswith(".txt"):
                filePath = os.path.join(root,file)
                shutil.copy(filePath, dest)
        break
    return length

def write_json(json_path,num_of_files,source,target):
    data={
        "source_folder":source,
        "target_folder":target,
        "num_of_files_copied":num_of_files
    }
    with open(json_path,'w') as f:
        json.dump(data, f)

def main(source, target):
    cwd = os.getcwd()
    source = os.path.join(cwd,source)
    target = os.path.join(cwd,target)
    # print(source ,"",target )
    num_of_files=copy_func(source,target)
    json_path=os.path.join(target,"metadata.json")
    write_json(json_path,num_of_files,source,target)

if __name__ == "__main__":
    args = sys.argv
    if(len(args)!=3):
        raise Exception("The program needs a source and destination folder to proceed")
    source, target = args[1:]
    main(source, target)
