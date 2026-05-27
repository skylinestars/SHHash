import imagehash
import sys

### 输入模式
### python HashCompare.py hash1 hash2

hash1 = ''
hash2 = ''
if len(sys.argv) == 3:
    hash1 = sys.argv[1]
    hash2 = sys.argv[2]
    
    print(f"hash1：{hash1}")
    print(f"hash2：{hash2}")
    
else:
    print("输入参数错误。")
    exit(0)

### 使用汉明距离计算hash的相似性
ihash1 = imagehash.hex_to_hash(hash1)
ihash2 = imagehash.hex_to_hash(hash2)
hmDis = 1 - (ihash1 - ihash2)/len(ihash1.hash)**2
print("相似性："+str(hmDis)) 