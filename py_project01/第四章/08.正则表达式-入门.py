import re

s1 = "18969999999是我的手机号，你记住了吗？我的另一个手机号是15989768899，两个QQ号分别是123456789 和 189656546899 你记住了吗？"
s2 = "我的手机号是18969999999，你记住了吗？我的另一个手机号是15989768899，两个QQ号分别是123456789 和 189656546899 你记住了吗？"

# match - 从字符串的开头开始匹配(只匹配第一个匹配项) ----->Match 对象
# result=re.match(r"1[3-9]\d{9}", s1 )
# print(result.group()) #获取匹配到的内容
# print(result.span()) #获取匹配到的索引（内容的起始和结束位置）
# print(result.start()) #获取匹配到的起始位置
# print(result.end()) #获取匹配到的结束位置



# search - 从字符串的任意位置开始匹配，搜索第一个匹配项 ----->Match 对象
# result=re.search(r"1[3-9]\d{9}", s2 )
# print(result.group()) #获取匹配到的内容
# print(result.span()) #获取匹配到的索引（内容的起始和结束位置）
# print(result.start()) #获取匹配到的起始位置
# print(result.end()) #获取匹配到的结束位置

# findall - 找到所有匹配的字符串 -----> 匹配到的内容的列表
result=re.findall(r"1[3-9]\d{9}", s2 )
print(result)


