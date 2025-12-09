import sys
import argparse
import os
import shutil

parser = argparse.ArgumentParser()
parser.add_argument('--folder_name')

args = parser.parse_args()

def main(argv, argc) :

    error_list = []
    label_file_list = os.listdir('./labels/'+argc.folder_name)
    label_file_list.sort()

    for label_file in label_file_list :
        label_file_path = f'./labels/{argc.folder_name}/{label_file}'
        with open(label_file_path, 'r') as f :
            lines = f.readlines()
        for line in lines :
            if (len(line[:2].strip()) != 1) :
                error_list.append(label_file)
                break
    
    for error_file in error_list :

        error_file_path = f'./labels/{argc.folder_name}/{error_file}'
        with open(error_file_path, 'r') as f :
            lines = f.readlines()
        new_lines = list(map(lambda x: x[0] + ' ' + x[2:].lstrip(), lines))
        with open(error_file_path, 'w') as f :
            f.writelines(new_lines)
        print(error_file + " fix")

if __name__ == '__main__' :
    argv = sys.argv
    main(argv, args)   
