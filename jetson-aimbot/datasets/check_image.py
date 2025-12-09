import sys
import argparse
import os
import shutil
import matplotlib.pyplot as plt

parser = argparse.ArgumentParser()
parser.add_argument('--folder_name')
parser.add_argument('--file_name')

args = parser.parse_args()

def main(argv, argc) :
    img = plt.imread(f'./images/{argc.folder_name}/{argc.file_name}')
    plt.imshow(img)
    plt.show()

if __name__ == '__main__' :
    argv = sys.argv
    main(argv, args)

