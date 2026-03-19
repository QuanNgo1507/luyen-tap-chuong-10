import os
patch= "d:\\music\\muabui.mp3"
def get_filename_with_ext(file_path):
    return os.path.basename(file_path)
def get_filename_without_ext(file_path):
    filename= os.path.basename(file_path)
    return os.path.splitext(filename)[0]
print('ket qua 1: ', get_filename_with_ext(patch))
print('ket qua 2: ',get_filename_without_ext(patch))
