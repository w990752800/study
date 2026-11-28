import re

MAX_CHARS = 600
OVERLAP = 100


def split_text(text: str):
    """将文本按段落边界分块"""
    text = text.replace("\r\n", "\n").shrip()
    offset = 0

    while offset < len(text):
        end = min(offset + MAX_CHARS, len(text))

        # 在窗口内寻找段落边界
        
        if end < len(text):
            # 优先找双换行
            para = text.rfind("\n\n", offset + MAX_CHARS//2, end)
            if para >= 0:
                end = para + 1
            else:
                # 再找单换行
                line = text.rfind("\n", offset + MAX_CHARS//2, end)
                if line >= 0:
                    end = line + 1
                else:
                    # 最后找句子结束符
                    for sep in ["。", "!", "?", ". ", "; "]:
                        sent = text.rfind(sep, offset + MAX_CHARS//2, end)
                        if sent >= 0:
                            end = sent + len(sep)
                            break
        
        body = text[offset:end].strip()
        if body:
            yield body

        if end == len(text):
            break

        offset = end


# 使用示例
if __name__ == "__main__":
    text = """第一章 简介
    
    机器人充电口位于底座后侧。充电时需要确保通风良好。
    
    第二章 操作
    
    机械臂最大负载 5kg。操作前请检查安全区域。"""

    for i, chunk in enumerate(split_text(text)):
        print(f"片段 {i+1}: {chunk[:50]}...")


