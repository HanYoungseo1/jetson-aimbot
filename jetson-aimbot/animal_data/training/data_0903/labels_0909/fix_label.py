import sys
import argparse
import os

parser = argparse.ArgumentParser()
parser.add_argument('--folder_name')
parser.add_argument('--class_num')

args = parser.parse_args()

def main(argv, argc) :
    label_file_list = os.listdir('./'+argc.folder_name)
    label_file_list.sort()

    for label_file in label_file_list :
        new_lines = []
        label_file_path = f'./{argc.folder_name}/{label_file}'
        with open(label_file_path, 'r') as f :
            lines = f.readlines()
        new_lines = list(map(lambda x: argc.class_num+' '+x[2:], lines))
        with open(label_file_path, 'w') as f :
            f.writelines(new_lines)
        print(label_file + "edit")

if __name__ == '__main__' :
    argv = sys.argv
    main(argv, args)

