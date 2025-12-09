import sys
import argparse
import os
import shutil

parser = argparse.ArgumentParser()
parser.add_argument('--folder_name')

args = parser.parse_args()

def main(argv, argc) :

    label_file_list = os.listdir('./labels/'+argc.folder_name)
    label_file_list.sort()

    for label_file in label_file_list :
        label_file_path = f'./labels/{argc.folder_name}/{label_file}'
        with open(label_file_path, 'r') as f :
            lines = f.readlines()
        for line in lines :
            if (line[0] != str(int(label_file[2]) - 1)) :
                print(label_file, line[0])

    print("finish")

if __name__ == '__main__' :
    argv = sys.argv
    main(argv, args)   
