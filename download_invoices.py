#!/usr/bin/env python3
"""
从Gmail下载"电子发票"主题邮件的XML附件
"""
import imaplib
import email
import os
import re
from email.header import decode_header

# Gmail配置
EMAIL = 'li.lebin@gmail.com'
PASSWORD = 'sjrz yeya rtne apnj'  # 应用专用密码
IMAP_SERVER = 'imap.gmail.com'

# 创建下载目录
DOWNLOAD_DIR = '/root/.openclaw/workspace/invoices'
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

def download_xml_attachments():
    """连接Gmail并下载XML附件"""
    print("🔌 正在连接Gmail...")
    
    # 连接Gmail
    mail = imaplib.IMAP4_SSL(IMAP_SERVER)
    mail.login(EMAIL, PASSWORD)
    mail.select('INBOX')
    
    # 搜索主题为"电子发票"的邮件 - 使用BASE64编码
    print("📧 正在搜索'电子发票'主题的邮件...")
    # 用GBK编码的主题搜索
    search_criteria = 'SUBJECT "=?GBK?B?xPq1xOy6zQ==?="'
    status, message_ids = mail.search('GBK', search_criteria)
    
    if status != 'OK':
        print("❌ 搜索失败")
        return
    
    # 获取邮件ID列表
    message_ids = message_ids[0].split()
    total_emails = len(message_ids)
    print(f"✅ 找到 {total_emails} 封邮件")
    
    if total_emails == 0:
        print("没有找到任何邮件")
        return
    
    # 遍历每封邮件
    downloaded_count = 0
    
    for idx, msg_id in enumerate(message_ids, 1):
        print(f"\n📬 处理第 {idx}/{total_emails} 封邮件...")
        
        # 获取邮件内容
        status, msg_data = mail.fetch(msg_id, '(RFC822)')
        if status != 'OK':
            print(f"  ⚠️ 获取邮件失败")
            continue
            
        msg = email.message_from_bytes(msg_data[0][1])
        
        # 遍历邮件的每个部分
        if msg.is_multipart():
            for part in msg.walk():
                content_type = part.get_content_type()
                filename = part.get_filename()
                
                # 检查是否是XML附件
                if filename and ('xml' in filename.lower() or 
                                content_type == 'application/xml' or
                                content_type == 'text/xml'):
                    # 获取文件内容
                    attachment_data = part.get_payload(decode=True)
                    if attachment_data:
                        # 清理文件名
                        clean_filename = re.sub(r'[^\w\-.]', '_', filename)
                        filepath = os.path.join(DOWNLOAD_DIR, clean_filename)
                        
                        # 保存文件
                        with open(filepath, 'wb') as f:
                            f.write(attachment_data)
                        
                        print(f"  ✅ 下载: {clean_filename}")
                        downloaded_count += 1
                        break  # 每封邮件只下载第一个XML附件
        else:
            # 非multipart邮件
            filename = msg.get_filename()
            if filename and 'xml' in filename.lower():
                attachment_data = msg.get_payload(decode=True)
                if attachment_data:
                    clean_filename = re.sub(r'[^\w\-.]', '_', filename)
                    filepath = os.path.join(DOWNLOAD_DIR, clean_filename)
                    with open(filepath, 'wb') as f:
                        f.write(attachment_data)
                    print(f"  ✅ 下载: {clean_filename}")
                    downloaded_count += 1
    
    # 关闭连接
    mail.close()
    mail.logout()
    
    print(f"\n🎉 完成！共下载 {downloaded_count} 个XML文件")
    print(f"📁 文件保存在: {DOWNLOAD_DIR}")
    
    # 列出所有下载的文件
    files = os.listdir(DOWNLOAD_DIR)
    print(f"\n📋 文件列表 ({len(files)} 个):")
    for f in sorted(files):
        print(f"  - {f}")

if __name__ == '__main__':
    download_xml_attachments()
