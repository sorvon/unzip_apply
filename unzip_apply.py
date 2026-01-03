import zipfile
import os
import shutil

dir_path = input("请输入文件夹路径：")
# dir_path = r'D:\Coding\unzip_apply\test_file\普票'

for filename in os.listdir(dir_path):
    filepath = f'{dir_path}/{filename}'
    try:
        with zipfile.ZipFile(filepath, 'r') as zip_ref:
            for name in zip_ref.namelist():
                if 'apply.zip' in name:
                    zip_ref.extract(name, f'{dir_path}/tmp')
                    # print(f'{dir_path}/tmp/{name}')
                    with zipfile.ZipFile(
                        f'{dir_path}/tmp/{name}', 'r') as apply_zip:
                        for apply_name in apply_zip.namelist():
                            nest_name, ext = os.path.splitext(apply_name)
                            if ext == '.zip':
                                apply_zip.extract(apply_name, f'{dir_path}/tmp')
                                with zipfile.ZipFile(f'{dir_path}/tmp/{apply_name}', 'r') as nest_zip:
                                    nest_zip.extractall(f'{dir_path}/apply/{nest_name}')
                            else:
                                apply_zip.extract(apply_name, f'{dir_path}/apply')
    except:
        pass

shutil.rmtree(f'{dir_path}\\tmp')