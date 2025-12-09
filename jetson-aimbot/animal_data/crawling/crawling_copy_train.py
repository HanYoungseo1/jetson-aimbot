import sys
import argparse
import os
import random

parser = argparse.ArgumentParser()
parser.add_argument('--train-percent')

args = parser.parse_args()

def main(argv, argc) :

    percent = int(argc.train_percent) / 100

    directory_list = os.listdir('./images')
    directory_list.sort()

    for directory in directory_list :
        file_list = os.listdir('./images/'+directory)
        file_list = list(map(lambda x: x[:-3], file_list))
        file_list.sort()
        
        train_num = round(percent * len(file_list))

        train_copy_file_list = random.sample(file_list, train_num)
        val_copy_file_list = list(set(file_list) - set(train_copy_file_list))
        train_copy_file_list.sort()
        val_copy_file_list.sort()
        
        cnt = 0
        for copy_file in train_copy_file_list :
            os.system(f'cp ./images/{directory}/{copy_file}jpg ../../datasets/data_0905/images/train/')
            os.system(f'cp ./labels/{directory}/{copy_file}txt ../../datasets/data_0905/labels/train/')
            cnt += 1
        print(f'training: copied {cnt}')
        cnt = 0

        for copy_file in val_copy_file_list :
            os.system(f'cp ./images/{directory}/{copy_file}jpg ../../datasets/data_0905/images/valid/')
            os.system(f'cp ./labels/{directory}/{copy_file}txt ../../datasets/data_0905/labels/valid/')
            cnt += 1
        print(f'validation: copied {cnt}')
       
if __name__ == '__main__' :
    argv = sys.argv
    main(argv, args)
