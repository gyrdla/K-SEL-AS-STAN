import sys
import json
import random
from PyQt5.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QWidget, QTextEdit, 
                            QLineEdit, QGroupBox, QPushButton, QLabel, QHBoxLayout, 
                            QInputDialog, QListWidget, QTabWidget, QTableWidget, 
                            QTableWidgetItem, QComboBox, QDateEdit, QDialogButtonBox,
                            QDialog, QMessageBox, QFormLayout, QListWidgetItem, QScrollArea,
                            QHeaderView, QSizePolicy, QStackedWidget, QFrame)
from PyQt5.QtCore import Qt, QTimer, QDate, QSize
from PyQt5.QtGui import QColor, QPalette, QIntValidator, QFont

class PersonalAssistant(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🍭 Kişisel Şeker Asistanı")
        self.setMinimumSize(900, 650)
        
        # Veri dosyaları
        self.data_file = "asistan_verileri.json"
        self.data = self.load_data()
        
        # Tema ayarları
        self.setup_candy_theme()
        
        # Ana widget
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        
        # Başlık
        self.setup_header()
        
        # Ana içerik alanı
        self.setup_main_content()
        
        # Hoş geldin mesajı
        QTimer.singleShot(1000, self.show_welcome_message)

    def setup_header(self):
        """Başlık ve menüyü oluşturur"""
        header = QWidget()
        header_layout = QVBoxLayout(header)
        
        # Başlık
        title = QLabel("🍬 Kişisel Şeker Asistanı 🍬")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            font-size: 24px; 
            font-weight: bold; 
            color: #ff66b2;
            padding: 10px;
        """)
        
        # Menü butonları
        menu = QWidget()
        menu_layout = QHBoxLayout(menu)
        menu_layout.setContentsMargins(0, 0, 0, 10)
        
        self.tab_buttons = []
        tabs = [
            ("🏠 Ana Sayfa", self.create_home_tab),
            ("✨ Dijital", self.create_digital_tab),
            ("📦 Projeler", self.create_projects_tab),
            ("💡 Fikirler", self.create_ideas_tab),
            ("🎯 Hedefler", self.create_goals_tab)
        ]
        
        for text, callback in tabs:
            btn = QPushButton(text)
            btn.setCheckable(True)
            btn.setFixedHeight(40)
            btn.clicked.connect(lambda _, c=callback: self.show_tab(c))
            menu_layout.addWidget(btn)
            self.tab_buttons.append(btn)
        
        # İlk butonu seçili yap
        if self.tab_buttons:
            self.tab_buttons[0].setChecked(True)
        
        header_layout.addWidget(title)
        header_layout.addWidget(menu)
        self.main_layout.addWidget(header)

    def setup_main_content(self):
        """Ana içerik alanını oluşturur"""
        self.content_stack = QStackedWidget()
        
        # Tüm sekmeleri oluştur
        self.tabs = {
            "home": self.create_home_tab(),
            "digital": self.create_digital_tab(),
            "projects": self.create_projects_tab(),
            "ideas": self.create_ideas_tab(),
            "goals": self.create_goals_tab()
        }
        
        for tab in self.tabs.values():
            scroll = QScrollArea()
            scroll.setWidgetResizable(True)
            scroll.setWidget(tab)
            scroll.setFrameShape(QFrame.NoFrame)
            self.content_stack.addWidget(scroll)
        
        self.main_layout.addWidget(self.content_stack)

    def show_tab(self, tab_creator):
        """İlgili sekme gösterilir"""
        tab_name = tab_creator.__name__.replace("create_", "").replace("_tab", "")
        for i, (name, tab) in enumerate(self.tabs.items()):
            if name == tab_name:
                self.content_stack.setCurrentIndex(i)
                break

    def setup_candy_theme(self):
        """Tema ayarları"""
        palette = self.palette()
        palette.setColor(QPalette.Window, QColor(255, 245, 250))
        palette.setColor(QPalette.Base, QColor(255, 255, 255))
        palette.setColor(QPalette.Button, QColor(255, 200, 220))
        self.setPalette(palette)
        
        self.setStyleSheet("""
            QWidget {
                font-family: 'Segoe UI';
                font-size: 14px;
            }
            QPushButton {
                background-color: #ffb6c1;
                color: #5a3d5a;
                border-radius: 8px;
                padding: 8px;
                border: none;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #ff9ebb;
            }
            QPushButton:checked {
                background-color: #ff85a2;
                color: white;
            }
            QGroupBox {
                border: 1px solid #ffc0cb;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 25px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
            QTableWidget, QListWidget, QTextEdit {
                border: 1px solid #ffd6e0;
                border-radius: 6px;
                background: white;
            }
            QLineEdit {
                padding: 5px;
                border-radius: 5px;
                border: 1px solid #ffd6e0;
            }
        """)

    def create_home_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Hakkımda
        about_group = QGroupBox("Hakkımda")
        about_layout = QVBoxLayout()
        self.about_text = QTextEdit()
        self.about_text.setPlaceholderText("Kendiniz hakkında bilgiler...")
        self.about_text.setMaximumHeight(100)
        about_layout.addWidget(self.about_text)
        about_group.setLayout(about_layout)
        layout.addWidget(about_group)
        
        # Hızlı erişim
        quick_group = QGroupBox("Hızlı Erişim")
        quick_layout = QHBoxLayout()
        
        buttons = [
            ("📂 Projeler", lambda: self.show_tab(self.create_projects_tab)),
            ("📚 Kitaplar", self.show_books),
            ("🎨 Sanat", self.show_art)
        ]
        
        for text, func in buttons:
            btn = QPushButton(text)
            btn.setFixedHeight(60)
            btn.clicked.connect(func)
            quick_layout.addWidget(btn)
        
        quick_group.setLayout(quick_layout)
        layout.addWidget(quick_group)
        
        layout.addStretch()
        return tab

    def create_digital_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Hesaplar
        accounts_group = QGroupBox("Hesaplar")
        accounts_layout = QVBoxLayout()
        
        self.accounts_table = QTableWidget(0, 4)
        self.accounts_table.setHorizontalHeaderLabels(["Platform", "Kullanıcı Adı", "Durum", "Son Giriş"])
        self.accounts_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.accounts_table.verticalHeader().setVisible(False)
        
        accounts_layout.addWidget(self.accounts_table)
        
        # Butonlar
        btn_layout = QHBoxLayout()
        buttons = [
            ("➕ Ekle", self.add_account),
            ("📦 Arşivle", self.archive_account),
            ("🔄 Yenile", self.refresh_accounts)
        ]
        
        for text, func in buttons:
            btn = QPushButton(text)
            btn.setFixedWidth(100)
            btn.clicked.connect(func)
            btn_layout.addWidget(btn)
        
        accounts_layout.addLayout(btn_layout)
        accounts_group.setLayout(accounts_layout)
        layout.addWidget(accounts_group)
        
        return tab

    def create_projects_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Projeler
        projects_group = QGroupBox("Projelerim")
        projects_layout = QVBoxLayout()
        
        self.projects_table = QTableWidget(0, 5)
        self.projects_table.setHorizontalHeaderLabels(["Ad", "Durum", "Başlangıç", "Bitiş", "İlerleme"])
        self.projects_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        projects_layout.addWidget(self.projects_table)
        
        # Butonlar
        btn_layout = QHBoxLayout()
        buttons = [
            ("➕ Yeni Proje", self.add_project),
            ("✏️ Düzenle", self.edit_project),
            ("🗑️ Sil", self.delete_project)
        ]
        
        for text, func in buttons:
            btn = QPushButton(text)
            btn.setFixedWidth(120)
            btn.clicked.connect(func)
            btn_layout.addWidget(btn)
        
        projects_layout.addLayout(btn_layout)
        projects_group.setLayout(projects_layout)
        layout.addWidget(projects_group)
        
        return tab

    def create_ideas_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Fikirler
        ideas_group = QGroupBox("Fikir Kutusu")
        ideas_layout = QVBoxLayout()
        
        self.ideas_list = QListWidget()
        self.ideas_list.setAlternatingRowColors(True)
        
        ideas_layout.addWidget(self.ideas_list)
        
        # Giriş alanı
        input_layout = QHBoxLayout()
        self.idea_input = QLineEdit()
        self.idea_input.setPlaceholderText("Yeni fikir ekle...")
        input_layout.addWidget(self.idea_input)
        
        add_btn = QPushButton("➕ Ekle")
        add_btn.setFixedWidth(100)
        add_btn.clicked.connect(self.add_idea)
        input_layout.addWidget(add_btn)
        
        ideas_layout.addLayout(input_layout)
        
        # İşlem butonları
        action_layout = QHBoxLayout()
        buttons = [
            ("⭐ Öne Çıkar", self.highlight_idea),
            ("📦 Proje Yap", self.convert_to_project),
            ("🗑️ Sil", self.delete_idea)
        ]
        
        for text, func in buttons:
            btn = QPushButton(text)
            btn.setFixedWidth(120)
            btn.clicked.connect(func)
            action_layout.addWidget(btn)
        
        ideas_layout.addLayout(action_layout)
        ideas_group.setLayout(ideas_layout)
        layout.addWidget(ideas_group)
        
        return tab

    def create_goals_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Haftalık hedefler
        weekly_group = QGroupBox("Haftalık Hedefler")
        weekly_layout = QVBoxLayout()
        
        self.goals_list = QListWidget()
        self.goals_list.setAlternatingRowColors(True)
        
        weekly_layout.addWidget(self.goals_list)
        
        # Giriş alanı
        input_layout = QHBoxLayout()
        self.goal_input = QLineEdit()
        self.goal_input.setPlaceholderText("Yeni hedef ekle...")
        input_layout.addWidget(self.goal_input)
        
        add_btn = QPushButton("➕ Ekle")
        add_btn.setFixedWidth(100)
        add_btn.clicked.connect(self.add_goal)
        input_layout.addWidget(add_btn)
        
        weekly_layout.addLayout(input_layout)
        
        # İşlem butonları
        action_layout = QHBoxLayout()
        buttons = [
            ("✅ Tamamlandı", self.complete_goal),
            ("📅 Ertelendi", self.postpone_goal),
            ("🗑️ Sil", self.delete_goal)
        ]
        
        for text, func in buttons:
            btn = QPushButton(text)
            btn.setFixedWidth(120)
            btn.clicked.connect(func)
            action_layout.addWidget(btn)
        
        weekly_layout.addLayout(action_layout)
        weekly_group.setLayout(weekly_layout)
        layout.addWidget(weekly_group)
        
        return tab

    # Veri işlemleri
    def load_data(self):
        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {
                "about": "",
                "accounts": [],
                "projects": [],
                "ideas": [],
                "goals": []
            }

    def save_data(self):
        try:
            with open(self.data_file, "w", encoding="utf-8") as f:
                json.dump(self.data, f, indent=4, ensure_ascii=False)
        except Exception as e:
            QMessageBox.critical(self, "Hata", f"Veri kaydedilemedi: {str(e)}")

    # İşlevler
    def add_idea(self):
        try:
            text = self.idea_input.text().strip()
            if not text:
                QMessageBox.warning(self, "Uyarı", "Lütfen bir fikir yazın!")
                return
                
            self.ideas_list.addItem(text)
            self.data.setdefault("ideas", []).append({
                "text": text,
                "date": QDate.currentDate().toString("yyyy-MM-dd")
            })
            self.idea_input.clear()
            self.save_data()
            
        except Exception as e:
            QMessageBox.critical(self, "Hata", f"Fikir eklenemedi: {str(e)}")

    def add_account(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Yeni Hesap Ekle")
        layout = QVBoxLayout(dialog)
        
        form = QFormLayout()
        platform = QLineEdit()
        username = QLineEdit()
        status = QComboBox()
        status.addItems(["Aktif", "Pasif", "Arşivlendi"])
        
        form.addRow("Platform:", platform)
        form.addRow("Kullanıcı Adı:", username)
        form.addRow("Durum:", status)
        
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        
        layout.addLayout(form)
        layout.addWidget(buttons)
        
        if dialog.exec_() == QDialog.Accepted:
            row = self.accounts_table.rowCount()
            self.accounts_table.insertRow(row)
            self.accounts_table.setItem(row, 0, QTableWidgetItem(platform.text()))
            self.accounts_table.setItem(row, 1, QTableWidgetItem(username.text()))
            self.accounts_table.setItem(row, 2, QTableWidgetItem(status.currentText()))
            self.accounts_table.setItem(row, 3, QTableWidgetItem(QDate.currentDate().toString("yyyy-MM-dd")))
            
            self.data.setdefault("accounts", []).append({
                "platform": platform.text(),
                "username": username.text(),
                "status": status.currentText(),
                "last_login": QDate.currentDate().toString("yyyy-MM-dd")
            })
            self.save_data()

    def show_welcome_message(self):
        messages = [
            "Merhaba! Bugün neler yapalım? 🍭",
            "Hadi biraz üretken olalım! ✨",
            "Yeni fikirler bekliyor... 💡"
        ]
        self.statusBar().showMessage(random.choice(messages), 3000)

    # Diğer metodlar...
    def show_books(self):
        QMessageBox.information(self, "Kitaplar", "Kitap listesi gösterilecek...")
        
    def show_art(self):
        QMessageBox.information(self, "Sanat", "Sanat çalışmaları gösterilecek...")
        
    def archive_account(self):
        QMessageBox.information(self, "Arşivle", "Hesap arşivlendi...")
        
    def refresh_accounts(self):
        QMessageBox.information(self, "Yenile", "Hesaplar yenilendi...")
        
    def add_project(self):
        QMessageBox.information(self, "Proje Ekle", "Yeni proje eklenecek...")
        
    def edit_project(self):
        QMessageBox.information(self, "Düzenle", "Proje düzenlenecek...")
        
    def delete_project(self):
        QMessageBox.information(self, "Sil", "Proje silinecek...")
        
    def highlight_idea(self):
        QMessageBox.information(self, "Öne Çıkar", "Fikir öne çıkarıldı...")
        
    def convert_to_project(self):
        QMessageBox.information(self, "Proje Yap", "Fikir projeye dönüştürüldü...")
        
    def delete_idea(self):
        QMessageBox.information(self, "Sil", "Fikir silindi...")
        
    def add_goal(self):
        QMessageBox.information(self, "Hedef Ekle", "Yeni hedef eklendi...")
        
    def complete_goal(self):
        QMessageBox.information(self, "Tamamlandı", "Hedef tamamlandı...")
        
    def postpone_goal(self):
        QMessageBox.information(self, "Ertelendi", "Hedef ertelendi...")
        
    def delete_goal(self):
        QMessageBox.information(self, "Sil", "Hedef silindi...")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Font ayarı
    font = QFont()
    font.setFamily("Segoe UI")
    font.setPointSize(10)
    app.setFont(font)
    
    window = PersonalAssistant()
    window.show()
    sys.exit(app.exec_())