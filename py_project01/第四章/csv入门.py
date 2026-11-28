# csv操作 - 方式一:文件操作的原始方式
# 写
# with open("csv_data/01.csv", "w", encoding="utf-8") as f:
#    f.write("姓名,年龄,性别,爱好\n") # 写入表头
#    f.write("张三,18,男,编程\n") # 写入数据
#    f.write("李四,19,女,'游戏,足球'\n")
#    f.write("王五,20,男,电影\n")
#    f.write("赵六,21,女,音乐\n")
#    f.write("孙七,22,男,体育\n")

# 读
# with open("csv_data/01.csv", "r", encoding="utf-8") as f:
#    for line in f:
#       print(line.strip())

# csv操作 - 方式二:csv (推荐)
import csv
with open("csv_data/02.csv", "w", encoding="utf-8", newline="") as f:
   write = csv.DictWriter(f, fieldnames=["姓名", "年龄", "性别", "爱好"])
   write.writeheader() #写入表头
   write.writerow({"姓名": "张三", "年龄": 18, "性别": "男", "爱好": "编程"}) #写入数据
   write.writerow({"姓名": "李四", "年龄": 19, "性别": "女", "爱好": "游戏,足球"})
   write.writerow({"姓名": "王五", "年龄": 20, "性别": "男", "爱好": "电影"})
   write.writerow({"姓名": "赵六", "年龄": 21, "性别": "女", "爱好": "音乐"})

#读
with open("csv_data/02.csv", "r", encoding="utf-8", newline="") as f:
   reader = csv.DictReader(f)
   for row in reader:
      print(row)
