import sys
import argparse
import os

parser = argparse.ArgumentParser()
parser.add_argument('--folder_name')

args = parser.parse_args()

def main(argv, argc) :

    directory_list = os.listdir(argc.folder_name)
    
    for directory in directory_list :
        label_file_list = os.listdir(f'{argc.folder_name}/{directory}')
        label_file_list.sort()
        cnt = 0
        for label_file in label_file_list :
            image_file = f'./unlabeled_images/{directory}/{label_file[:-3]}jpg'
            os.system(f'cp {image_file} ./images/{directory}')
            cnt += 1
        print(f'{directory} : {cnt} copied')

if __name__ == '__main__' :
    argv = sys.argv
    main(argv, args)
