from PIL import Image
import imagehash
import numpy as np
import os
import sys

### 输入模式
### python CreateImg.py D:\Data\model\fbx\out D:\Data\model\fbx\out\data.hash 8

### int类型的数据转换为rgb
def int_to_rgb(color_int):
    r = (color_int >> 16) & 255
    g = (color_int >> 8) & 255
    b = color_int & 255
    return r, g, b

### 创建图像
def create_img(file_path, hash_size):
    onepath = file_path
    spherical_harmonics_coefficients  = []
    with open(onepath, 'r') as file:
        line = file.readline()
        line = file.readline().strip()
        spherical_harmonics_coefficients  = line.split(" ")
    for i in range(len(spherical_harmonics_coefficients )):
        spherical_harmonics_coefficients [i] = float(spherical_harmonics_coefficients [i])

    # 创建图像
    image_size = (544, 1)
    img = Image.new('RGB', image_size, (255,255,255))
    pixels = img.load()
    for i in range(image_size[0]):
        pix = int((spherical_harmonics_coefficients[i]+1)*1000000)
        r,g,b = int_to_rgb(pix)
        pixels[i, 0] = (r, g, b)
        #pixels[i, 0] = int(normalized_coefficients[i] * 255)
        #for j in range(image_size[1]):
            #index = (i * image_size[1] + j) % len(normalized_coefficients)
            #pixel_value = int(normalized_coefficients[i] * 255)
            #pixels[i, j] = pixel_value
    parent_dir = os.path.dirname(file_path)
    file_name = os.path.basename(file_path)
    img_foder = parent_dir+'/img/'
    if not os.path.exists(img_foder):
        os.makedirs(img_foder)
    #img.save(img_foder+file_name+'.jpg', 'JPEG')
    file_hash = imagehash.dhash(img, hash_size)
    return file_hash

directory_path = './'
output_path = ''
hash_size = 8
if len(sys.argv) >= 3:
    directory_path = sys.argv[1]
    output_path = sys.argv[2]
    if len(sys.argv) > 3:
        hash_size = int(sys.argv[3])
    print(f"输入目录为：{directory_path}")
    print(f"输出文件：{output_path}")
    print(f"Hash Size: {hash_size}")
else:
    print("输入参数错误。")
    exit(0)

### 查找当前文件夹下所有数据文件
sd_files = []
for root, dirs, files in os.walk(directory_path):
    for file in files:
        if file.endswith('.sd'):
            sd_files.append(os.path.join(root, file))

### 所有数据文件构建hash值
all_hash = {}
for sd_file in sd_files:
    hash_value = create_img(sd_file, hash_size)
    all_hash[sd_file] = hash_value

with open(output_path, "w") as file:
    for key, value in all_hash.items():
        file.write(key + ":" +str(value)+ "\n")

    