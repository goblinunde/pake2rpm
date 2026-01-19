Buildroot: /home/yyt/Downloads/pake/chatgpt-1.0.0
Name: chatgpt
Version: 1.0.0
Release: 2
Summary: ChatGPT Desktop App (Pake)
License: see /usr/share/doc/chatgpt/copyright
Distribution: Fedora
Group: Applications/Internet

%define _rpmdir ../
%define _rpmfilename %%{NAME}-%%{VERSION}-%%{RELEASE}.%%{ARCH}.rpm
%define _unpackaged_files_terminate_build 0

%description
ChatGPT desktop application converted from deb via alien and manually optimized.

%post
# 安装后刷新图标和桌面数据库，确保彩色图标立即生效
/usr/bin/update-desktop-database &> /dev/null || :
/usr/bin/gtk-update-icon-cache /usr/share/icons/hicolor &> /dev/null || :

%postun
# 卸载后刷新环境
/usr/bin/update-desktop-database &> /dev/null || :
/usr/bin/gtk-update-icon-cache /usr/share/icons/hicolor &> /dev/null || :

%files
# 1. 可执行二进制文件
"/usr/bin/pake-chatgpt"

# 2. 程序私有资源目录
"/usr/lib/chatgpt"

# 3. 彩色图标文件
"/usr/share/icons/hicolor/512x512/apps/pake-chatgpt.png"

# 4. 桌面快捷方式 (仅保留这个，确保菜单里只有一个图标)
"/usr/share/applications/chatgpt.desktop"

# 排除会导致双图标和冲突的文件/目录
%exclude "/usr/share/applications/com.pake.chatgpt.desktop"
