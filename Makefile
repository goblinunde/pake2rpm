# 默认要处理的包名
PKG ?= gemini_1.0.0_amd64.deb

.PHONY: all build clean help

all: build

build:
	@echo "开始处理包: $(PKG)"
	./pake2rpm.sh $(PKG)

install:
	@echo "正在安装生成的 RPM..."
	@# 自动寻找刚才生成的最新 RPM
	sudo dnf install ../$$(basename $(PKG) | cut -d'_' -f1 | tr '[:upper:]' '[:lower:]')-*.rpm

clean:
	@echo "使用 root 权限清理构建临时文件..."
	sudo rm -rf *-1.0.0/
	sudo rm -f *.rpm

help:
	@echo "用法:"
	@echo "  make build PKG=xxx.deb   # 转换并修复"
	@echo "  make install PKG=xxx.deb # 安装"
	@echo "  make clean               # 清理 (需密码)"