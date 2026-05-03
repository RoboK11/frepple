import os
import re

# 常见单词列表，用于分割
COMMON_WORDS = {
    'actual', 'inventory', 'level', 'end', 'annual', 'budget', 'data', 'monthly',
    'base', 'conversion', 'factor', 'bom', 'single', 'alt', 'spec', 'yield',
    'business', 'type', 'currency', 'rate', 'customer', 'order', 'feedback',
    'operation', 'capacity', 'cost', 'unit', 'forecast', 'inventory',
    'specification', 'lane', 'leg', 'mask', 'material', 'system', 'mat',
    'sys', 'prod', 'period', 'relation', 'module', 'panel', 'correspondence',
    'oled', 'product', 'characteristic', 'in', 'productlevel', 'provider',
    'reply', 'safety', 'stock', 'sales', 'segment', 'shared', 'res', 'cap',
    'stocking', 'point', 'storage', 'rack', 'tool', 'constraint', 'effective',
    'transition', 'unit', 'of', 'measure', 'pispip', 'wip', 'ds', 'id',
    'name', 'description', 'manufactured', 'date', 'pending', 'inspection',
    'quantity', 'manufacture'
}

def split_into_words(s: str) -> list:
    """尝试分割字符串为单词"""
    s_lower = s.lower()
    words = []
    i = 0
    while i < len(s_lower):
        found = False
        # 从最长到最短查找匹配的单词
        for word_len in range(min(20, len(s_lower) - i), 1, -1):
            candidate = s_lower[i:i+word_len]
            if candidate in COMMON_WORDS:
                words.append(s[i:i+word_len].capitalize())
                i += word_len
                found = True
                break
        if not found:
            words.append(s[i].capitalize())
            i += 1
    return words

def to_pascal_case(s: str) -> str:
    """
    将字符串转为 PascalCase
    """
    # 先尝试分割为单词
    words = split_into_words(s)
    if words:
        return ''.join(words)
    
    # 备用方法：插入空格分隔单词（匹配小写字母后接大写字母/数字）
    s = re.sub(r'([a-z])([A-Z0-9])', r'\1 \2', s)
    # 按空格/下划线分割，首字母大写后拼接
    words = re.split(r'[ _]+', s.strip())
    return ''.join(word.capitalize() for word in words if word)

def rename_files_to_pascal():
    """
    把当前目录下所有文件重命名为 PascalCase
    """
    for filename in os.listdir('.'):
        # 跳过目录本身
        if os.path.isdir(filename):
            continue
        
        # 分离文件名和后缀
        name_part, ext_part = os.path.splitext(filename)
        
        # 转 PascalCase
        new_name = to_pascal_case(name_part)
        new_filename = new_name + ext_part

        # 不重复改名
        if new_filename == filename:
            continue
        
        # 执行重命名
        os.rename(filename, new_filename)
        print(f"Renamed: {filename} -> {new_filename}")

if __name__ == "__main__":
    print("开始批量转为 PascalCase 文件名...\n")
    rename_files_to_pascal()
    print("\n完成！")