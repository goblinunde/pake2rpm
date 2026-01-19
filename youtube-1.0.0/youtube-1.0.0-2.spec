Buildroot: /home/yyt/Downloads/pake/youtube-1.0.0
Name: youtube
Version: 1.0.0
Release: 2
Summary: YouTube Desktop App (Pake)
License: see /usr/share/doc/youtube/copyright
Distribution: Fedora
Group: Applications/Internet

%define _rpmdir ../
%define _rpmfilename %%{NAME}-%%{VERSION}-%%{RELEASE}.%%{ARCH}.rpm
%define _unpackaged_files_terminate_build 0

%description
YouTube desktop application converted from deb and optimized for Fedora.

%post
# 安装后刷新图标缓存和桌面数据库，确保彩色图标立即生效
/usr/bin/update-desktop-database &> /dev/null || :
/usr/bin/gtk-update-icon-cache /usr/share/icons/hicolor &> /dev/null || :

%postun
# 卸载后同步刷新环境
/usr/bin/update-desktop-database &> /dev/null || :
/usr/bin/gtk-update-icon-cache /usr/share/icons/hicolor &> /dev/null || :

%files
# 1. 可执行二进制文件
"/usr/bin/pake-youtube"

# 2. 程序私有资源目录
"/usr/lib/youtube"

# 3. 核心图标文件
"/usr/share/icons/hicolor/512x512/apps/pake-youtube.png"

# 4. 桌面快捷方式 (仅保留 youtube.desktop 以显示彩色图标)
"/usr/share/applications/youtube.desktop"

# 排除会导致双图标和系统路径冲突的文件
%exclude "/usr/share/applications/com.pake.youtube.desktop"
