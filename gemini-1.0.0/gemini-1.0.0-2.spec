Buildroot: /home/yyt/Downloads/pake/gemini-1.0.0
Name: gemini
Version: 1.0.0
Release: 2
Summary: 🤱🏻 Gemini Desktop App (Pake)
License: see /usr/share/doc/gemini/copyright
Distribution: Fedora
Group: Applications/Internet

%define _rpmdir ../
%define _rpmfilename %%{NAME}-%%{VERSION}-%%{RELEASE}.%%{ARCH}.rpm
%define _unpackaged_files_terminate_build 0

%description
Gemini desktop application built with Pake.

%post
# 强制刷新图标和桌面数据库，确保彩色图标立即显示
/usr/bin/update-desktop-database &> /dev/null || :
/usr/bin/gtk-update-icon-cache /usr/share/icons/hicolor &> /dev/null || :
/usr/bin/touch --no-create /usr/share/icons/hicolor &> /dev/null || :

%files
# 1. 二进制执行文件
"/usr/bin/pake-gemini"

# 2. 程序依赖库和资源
"/usr/lib/gemini"

# 3. 彩色图标文件 (这是关键)
"/usr/share/icons/hicolor/512x512/apps/pake-gemini.png"

# 4. 桌面快捷方式 (只保留这一个)
"/usr/share/applications/gemini.desktop"

# 排除掉那个难看的、会导致重复的快捷方式
%exclude "/usr/share/applications/com.pake.gemini.desktop"
