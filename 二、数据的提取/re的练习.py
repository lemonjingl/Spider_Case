import re

# 一、正则表达式常用函数
# 1.re.match(pattern,string)
string ='Hello,World!'
pattern=r'Hello'
result=re.match(pattern,string)
if result:
    print('匹配成功：',result.group())
else:
    print('匹配失败')

# 2.re.search(pattern,string)
string1='Hello,World!'
pattern1=r'World'
result1=re.search(pattern1,string1)
if result1:
    print('匹配成功：',result1.group())
else:
    print('匹配失败')

# 3.re.findall(pattern,string)
string2="ab12cd34ef56"
pattern2=r'\d+'
result2=re.findall(pattern2,string2)
print('匹配结果:',result2)

# 4.re.sub(pattern,repl,string)
string3='Hello,World!'
pattern3=r'World'
repl='Python'
result3=re.sub(pattern,repl,string3)
print('替换后的字符串：',result3)

# 5.re.split(pattern,string)
string4='apple,banana;cherry grape'
pattern4=r'[;, ]'
result4=re.split(pattern4,string4)
print('分割后的列表:',result4)

# 二、正则表达式的元字符
# 1.字符匹配
# 1.1 英文句号 .
# 匹配除换行符 \n 之外的任意一个字符。
string_1='abc\nn123'
pattern_1=r'a.c'
result_1=re.findall(pattern_1,string_1)
print('匹配结果:',result_1)

# 1.2 中括号 []
# 匹配包含在中括号内部的任意一个字符。
string_2='abc123'
pattern_2=r'[abc]'
result_2=re.findall(pattern_2,string_2)
print('匹配结果:',result_2)

# 1.3 管道符 |
# 用于在两个正则表达式之间进行或操作，只要满足其中一个模式即可匹配。
string_3='apple banana cherry'
pattern_3=r'apple|cheery'
result_3=re.findall(pattern_3,string_3)
print('匹配结果:',result_3)

# 1.4 乘法符号 ^
# 匹配字符串起始位置的内容。
string_4='Hello,World!'
pattern_4=r'^Hello'
result_4=re.findall(pattern_4,string_4)
print('匹配结果:',result_4)

# 1.5 货币符号 $
# 匹配字符串的结束位置的内容。
string_5='Hello,World!'
pattern_5=r'World!$'
result_5=re.findall(pattern_5,string_5)
print('匹配结果:',result_5)

# 1.6 量化符号 ？、*、+、{n}、{n,}、{m,n}
# ?：前面的元素是可选的，并且最多匹配 1 次。
s1='color colour'
p1=r'colou?r'
r1=re.findall(p1,s1)
print('匹配结果:',r1)

# *：前面的元素会被匹配 0 次或多次。
s2='ab abb abbb'
p2=r'ab*'
r2=re.findall(p2,s2)
print('匹配结果:',r2)

# +：前面的元素会被匹配 1 次或多次。
s3='ab abb abbb'
p3=r'ab+'
r3=re.findall(p3,s3)
print('匹配结果:',r3)

# {n}:前面的元素会正好匹配n次
s4='123 1234 12345'
p4=r'\d{3}'
r4=re.findall(p4,s4)
print('匹配结果:',r4)

# {n,}:前面的元素至少会被匹配n次
s5='123 1234 12345'
p5=r'\d{3,}'
r5=re.findall(p5,s5)
print('匹配结果:',r5)

# {m,n}:前面的元素至少匹配n次，至多匹配m次
s6='12 123 1234 12345'
p6=r'\d{2,4}'
r6=re.findall(p6,s6)
print('匹配结果:',r6)

# 2.转义字符
# 2.1  \w:匹配字母、数字合下划线
s_1='abc123_!@#'
p_1=r'\w'
r_1=re.findall(p_1,s_1)
print('匹配结果:',r_1)

# 2.2 \W:与\w相反，匹配非字母、数字和下划线的字符
s_2='abc123_!@#'
p_2=r'\W'
r_2=re.findall(p_2,s_2)
print('匹配结果:',r_2)

# 2.3 \s:匹配空白字符，如空格、制表符、换行符等。
s_3='Hello World\n'
p_3=r'\s'
r_3=re.findall(p_3,s_3)
print('匹配结果:',r_3)

# 2.4 \S:匹配非空白字符。
s_4='Hello World\n'
p_4=r'\S'
r_4=re.findall(p_4,s_4)
print('匹配结果:',r_4)

# 2.5 \d:匹配数字。
s_5='abc123'
p_5=r'\d'
r_5=re.findall(p_5,s_5)
print('匹配结果:',r_5)

# 2.6 \D:匹配非数字
s_6='abc123'
p_6=r'\D'
r_6=re.findall(p_6,s_6)
print('匹配结果:',r_6)

# 2.7 \b:匹配单词边界
s_7='hello world'
p_7=r'\bhello\b'
r_7=re.findall(p_7,s_7)
print('匹配结果:',r_7)

# 2.8 \B:匹配非单词边界
s_8='helloworld'
p_8=r'\Bworld\B'
r_8=re.findall(p_8,s_8)
print('匹配结果：',r_8)


