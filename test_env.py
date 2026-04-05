# 测试Python环境
import sys
import numpy as np
import torch

print("Python版本：", sys.version)
print("numpy矩阵运算：", np.array([1,2,3]) + np.array([4,5,6]))
print("GPU是否可用：", torch.cuda.is_available())
if torch.cuda.is_available():
    print("显卡型号：", torch.cuda.get_device_name(0))