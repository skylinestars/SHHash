# hash生成说明文档.md

### 运行环境说明

<span style="color:red">注意</span>：程序依赖python，需要安装python环境，安装网址：<a href="https://www.python.org/downloads/windows/">https://www.python.org/downloads/windows/</a>

安装好python，需要安装依赖库，请在cmd控制台执行

```shell
pip install imagehash
```

### hash值生成

> 运行CreateHash.bat（需要修改里面的内容）

CreateHash.bat 里面修改说明

```shell
CreateImg.py "D:\Data\model\fbx\out" "D:\Data\model\fbx\out\data1.hash" 16
```

`"D:\Data\model\fbx\out"`:表示后缀名为sd的数据文件路径目录，这个程序会去这个目录下查找所有后缀名为sd的数据文件

`"D:\Data\model\fbx\out\data1.hash"`：保存所有文件对应的hash值的输出文件

`16`：表示hash值的大小

### hash值对比

> 运行HashCompare.bat （需要修改里面的内容）

HashCompare.bat 里面修改说明

```shell
HashCompare.py "5e5e5e5e5e5e5e5e" "7c7c7c7c7c7c7c7c"
```

`"5e5e5e5e5e5e5e5e"`：表示对比的哈希值

`"7c7c7c7c7c7c7c7c"`：表示对比的另一个哈希值