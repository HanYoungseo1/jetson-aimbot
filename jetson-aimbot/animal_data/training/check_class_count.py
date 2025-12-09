import os

file_list = os.listdir('./labels')
file_list.sort()
cnt = 0
class_id = 1
tmp = 'A01'
for file_name in file_list :
    if tmp != file_name[:3] :
        print(tmp, ": ", cnt)
        cnt = 0
        class_id += 1
    tmp = file_name[:3]
    cnt += 1

print(tmp, ": ", cnt)
