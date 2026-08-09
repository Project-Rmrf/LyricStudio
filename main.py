"""
LyricStudio — Main Entry Point (Showcase Version)
Copyright (c) Project-Rmrf. All rights reserved.
"""

import sys
import os
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QFont, QIcon

class AppController:
    """
    애플리케이션 라이프사이클 및 윈도우 전환 컨트롤러
    """
    def __init__(self):
        # [Private Implementation] WelcomeWindow & MainApp 라이프사이클 관리
        pass

    def open_main_app(self, project_path: str):
        # [Private Implementation] 스플래시 화면 및 프로젝트 로드
        pass

    def create_new_project(self):
        # [Private Implementation] 새 프로젝트 생성 처리
        pass


def main():
    os.environ["QT_AUTO_SCREEN_SCALE_FACTOR"] = "1"
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    # [Showcase Note] UI 테마 및 번들 폰트(Pretendard JP) 로드
    print("[LyricStudio] Application Initialized.")

    controller = AppController()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
