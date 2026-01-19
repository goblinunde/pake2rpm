#!/bin/bash
set -e

DEB_FILE=$1
if [ -z "$DEB_FILE" ]; then
    echo "用法: $0 <package.deb>"
    exit 1
fi

# 获取基础包名（小写）
PACKAGE_NAME=$(basename "$DEB_FILE" | cut -d'_' -f1 | tr '[:upper:]' '[:lower:]')

echo "--- 1. 清理旧的构建残留 ---"
sudo rm -rf "${PACKAGE_NAME}-"*

echo "--- 2. 正在生成构建目录 (Alien) ---"
sudo alien -r -g "$DEB_FILE"

# 获取生成的目录名
BUILD_DIR=$(ls -d ${PACKAGE_NAME}-*/ | head -n 1)
SPEC_FILE=$(ls "$BUILD_DIR"/*.spec)
BUILD_DIR_ABS=$(readlink -f "$BUILD_DIR")

echo "--- 3. 正在修正权限与文件 ---"
# 物理删除冗余的 desktop 文件（防止双图标）
sudo rm -f "${BUILD_DIR}usr/share/applications/com.pake.${PACKAGE_NAME}.desktop"

echo "--- 4. 正在重构 Spec 文件 ---"
TEMP_SPEC="repair.spec"

# 提取原 Spec 的头部信息（Name, Version 等）
sudo sed -n '1,/^%description/p' "$SPEC_FILE" > "$TEMP_SPEC"

# 注入自定义脚本和刷新逻辑
cat <<EOF >> "$TEMP_SPEC"
(Auto-fixed for Fedora/Pake)

%post
/usr/bin/update-desktop-database &> /dev/null || :
/usr/bin/gtk-update-icon-cache /usr/share/icons/hicolor &> /dev/null || :

%postun
/usr/bin/update-desktop-database &> /dev/null || :
/usr/bin/gtk-update-icon-cache /usr/share/icons/hicolor &> /dev/null || :

%files
EOF

# 动态生成文件列表，排除冲突目录
sudo find "${BUILD_DIR}usr" -type f | sed "s|^${BUILD_DIR}||" | sed 's/^/"/;s/$/"/' >> "$TEMP_SPEC"
# 包含私有库目录本身
if [ -d "${BUILD_DIR}usr/lib/${PACKAGE_NAME}" ]; then
    echo "\"/usr/lib/${PACKAGE_NAME}\"" >> "$TEMP_SPEC"
fi

# 覆盖原 Spec
sudo mv "$TEMP_SPEC" "$SPEC_FILE"

echo "--- 5. 正在执行打包 (rpmbuild) ---"
sudo rpmbuild --buildroot "$BUILD_DIR_ABS" -bb "$SPEC_FILE"

echo "--- 完成！已生成 RPM ---"