#!/usr/bin/env python
"""
下载CommVQ预训练模型脚本
"""
import os
from huggingface_hub import snapshot_download

def download_models():
    """下载value codebook和key codebook"""
    
    # 创建模型存储目录
    model_dir = './models/commvq'
    os.makedirs(model_dir, exist_ok=True)
    
    print("=" * 60)
    print("开始下载CommVQ模型...")
    print("=" * 60)
    
    # 下载value codebook模型
    print("\n[1/2] 下载Value Codebook模型...")
    print("Repository: senfu/Llama-3.1-8B-Instruct-CommVQ-1bit")
    try:
        snapshot_download(
            'senfu/Llama-3.1-8B-Instruct-CommVQ-1bit',
            local_dir=os.path.join(model_dir, 'Llama-3.1-8B-Instruct-CommVQ-1bit'),
            repo_type='model'
        )
        print("✓ Value Codebook下载完成！")
    except Exception as e:
        print(f"✗ Value Codebook下载失败: {e}")
        return False
    
    # 下载key codebook
    print("\n[2/2] 下载Key Codebook...")
    print("Repository: senfu/Llama-3.1-8B-Instruct-CommVQ-1bit-codebook")
    try:
        snapshot_download(
            'senfu/Llama-3.1-8B-Instruct-CommVQ-1bit-codebook',
            local_dir=os.path.join(model_dir, 'Llama-3.1-8B-Instruct-CommVQ-1bit-codebook'),
            repo_type='model'
        )
        print("✓ Key Codebook下载完成！")
    except Exception as e:
        print(f"✗ Key Codebook下载失败: {e}")
        return False
    
    print("\n" + "=" * 60)
    print("所有模型下载完成！")
    print("=" * 60)
    print(f"\n模型已保存到: {os.path.abspath(model_dir)}")
    print("\n下一步：更新 evaluation/longbench/config/model2path.json")
    print("添加以下内容：")
    print('  "commvq-1bit": "' + os.path.abspath(os.path.join(model_dir, 'Llama-3.1-8B-Instruct-CommVQ-1bit')) + '"')
    
    return True

if __name__ == '__main__':
    success = download_models()
    if not success:
        exit(1)
