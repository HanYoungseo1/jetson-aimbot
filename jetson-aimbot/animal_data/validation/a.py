import os
import shutil

img_file_list = os.listdir('./images')
label_file_list = os.listdir('./labels')

img_file_list.sort()
label_file_list.sort()

for i in range(len(label_file_list)) :
    if img_file_list[i][:-3] != label_file_list[i][:-4] :
        print(label_file_list[i])
        print(img_file_list[i])
        break 



