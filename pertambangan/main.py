# -*- coding: utf-8 -*-
import sys
import os
import traceback

# Pastikan output console pakai utf-8 (menghindari UnicodeEncodeError di Windows)
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    # fallback jika Python versi lama tidak support reconfigure
    pass

from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QObject


class Main(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Lokasi folder program
        self.base_path = os.path.dirname(os.path.abspath(__file__))

        # Simpan referensi form yang dibuka agar tidak garbage-collected
        self.opened_forms = []

        # Load form utama (file .ui)
        ui_path = os.path.join(self.base_path, "form.ui")
        self.formUtama = self.load_ui(ui_path)

        # Pasang widget utama & menubar dari loaded UI
        if hasattr(self.formUtama, "centralwidget"):
            self.setCentralWidget(self.formUtama.centralwidget)
        if hasattr(self.formUtama, "menubar"):
            self.setMenuBar(self.formUtama.menubar)

        # Atur ukuran jendela sama dengan yang dirancang di Qt Designer
        try:
            self.resize(self.formUtama.size())
        except Exception:
            pass

        # Hubungkan action/menu
        self.setupConnections()

    def load_ui(self, file_path):
        """Load .ui file and return the root widget"""
        if not os.path.exists(file_path):
            raise RuntimeError(f"UI file tidak ditemukan: {file_path}")

        ui_file = QFile(file_path)
        if not ui_file.open(QFile.ReadOnly):
            raise RuntimeError(f"Gagal membuka UI file: {file_path}")

        loader = QUiLoader()
        form = loader.load(ui_file)
        ui_file.close()
        if form is None:
            raise RuntimeError(f"Loader gagal memuat: {file_path}")
        return form

    def setupConnections(self):
        """
        Cari action di form.ui dan hubungkan ke handler.
        Kita periksa beberapa kemungkinan nama action agar lebih toleran terhadap typo.
        """
        # mapping actionName -> handler
        possible_actions = {
            "actionFormOperator": self.bukaFormOperator,
            "actionFormChecklistUnit": self.bukaFormCheckList,
            # kadang ada typo di UI (From vs Form) -> periksa juga
            "actionFromChecklistUnit": self.bukaFormCheckList,
            "actionFormHauling": self.bukaFormHauling,
            "actionFormTroubleUnit": self.bukaFormTrouble,
            "actionFromToubleUnit": self.bukaFormTrouble,  # accomodate possible typo
        }

        print("\n===== MENGECEK KONEKSI MENU =====")
        for name, func in possible_actions.items():
            action = self.formUtama.findChild(QObject, name)
            if action:
                try:
                    action.triggered.connect(func)
                    print(f"[OK] Berhasil connect: {name}")
                except Exception as e:
                    print(f"[ERROR] Gagal connect {name}: {e}")
            else:
                print(f"[WARNING] Tidak menemukan action: {name}")
        print("=================================\n")

    # --- Handlers untuk membuka form (prefer import class Python, fallback ke .ui) ---
    def bukaFormOperator(self):
        """Buka Form Operator (prefer: Operator.py -> FormOperator)"""
        print("[INFO] Membuka Form Operator...")
        # coba import class Python
        try:
            from Operator import FormOperator
            form = FormOperator(self)
            self._show_and_register(form)
            return
        except Exception as e:
            print(f"[WARN] Tidak dapat import FormOperator: {e}")

        # fallback ke load .ui
        ui_path = os.path.join(self.base_path, "FormOperator.ui")
        self.openNewForm(ui_path)

    def bukaFormCheckList(self):
        """Buka Form Checklist (prefer: ChecklistUnit.py -> ChecklistUnit)"""
        print("[INFO] Membuka Form Checklist...")
        try:
            from ChecklistUnit import ChecklistUnit
            form = ChecklistUnit(self)
            self._show_and_register(form)
            return
        except Exception as e:
            print(f"[WARN] Tidak dapat import ChecklistUnit: {e}")

        # fallback
        ui_path = os.path.join(self.base_path, "FormCheckListUnit.ui")
        self.openNewForm(ui_path)

    def bukaFormHauling(self):
        """Buka Form Hauling"""
        print("[INFO] Membuka Form Hauling...")
        try:
            from FormHauling import FormHauling
            form = FormHauling(self)
            self._show_and_register(form)
            return
        except Exception as e:
            print(f"[WARN] Tidak dapat import FormHauling: {e}")

        ui_path = os.path.join(self.base_path, "FormHauling.ui")
        self.openNewForm(ui_path)

    def bukaFormTrouble(self):
        """Buka Form Trouble Unit"""
        print("[INFO] Membuka Form Trouble...")
        # coba beberapa kemungkinan nama class
        try:
            # prefer import with expected name
            from FormTroubleUnit import FormTroubleUnit
            form = FormTroubleUnit(self)
            self._show_and_register(form)
            return
        except Exception:
            pass

        try:
            # alternative class name
            from FormTroubleUnit import TroubleUnit
            form = TroubleUnit(self)
            self._show_and_register(form)
            return
        except Exception as e:
            print(f"[WARN] Tidak dapat import FormTroubleUnit/TroubleUnit: {e}")

        ui_path = os.path.join(self.base_path, "FormTroubleUnit.ui")
        self.openNewForm(ui_path)

    def openNewForm(self, ui_path):
        """
        Generic loader: jika ada file .py dengan class yang sesuai, coba import,
        jika tidak, load .ui langsung.
        """
        if not os.path.exists(ui_path):
            print(f"[ERROR] File tidak ditemukan: {ui_path}")
            return

        try:
            form_name = os.path.basename(ui_path).replace('.ui', '')
            print(f"[INFO] openNewForm: mencoba create {form_name}")

            # Mapping nama file.ui -> class import (bila ada)
            if form_name == "FormOperator":
                try:
                    from Operator import FormOperator
                    form = FormOperator(self)
                except Exception as e:
                    print(f"[WARN] gagal import Operator.FormOperator: {e}")
                    form = self.load_ui(ui_path)

            elif form_name == "FormCheckListUnit":
                try:
                    from ChecklistUnit import ChecklistUnit
                    form = ChecklistUnit(self)
                except Exception as e:
                    print(f"[WARN] gagal import ChecklistUnit.ChecklistUnit: {e}")
                    form = self.load_ui(ui_path)

            elif form_name == "FormHauling":
                try:
                    from FormHauling import FormHauling
                    form = FormHauling(self)
                except Exception as e:
                    print(f"[WARN] gagal import FormHauling: {e}")
                    form = self.load_ui(ui_path)

            elif form_name == "FormTroubleUnit":
                # coba dua kemungkinan class name
                try:
                    from FormTroubleUnit import FormTroubleUnit
                    form = FormTroubleUnit(self)
                except Exception:
                    try:
                        from FormTroubleUnit import TroubleUnit
                        form = TroubleUnit(self)
                    except Exception as e:
                        print(f"[WARN] gagal import trouble unit classes: {e}")
                        form = self.load_ui(ui_path)
            else:
                # fallback: load UI saja
                form = self.load_ui(ui_path)

            # tampilkan dan simpan referensi
            self._show_and_register(form)
            print(f"[OK] Form ditampilkan: {form_name}")

        except Exception as e:
            print(f"[ERROR] Gagal membuka form: {e}")
            traceback.print_exc()

    def _show_and_register(self, form_widget):
        """
        Utility: simpan referensi, show, dan fokus pada form yang dibuka.
        """
        if form_widget is None:
            print("[ERROR] form_widget is None, skip show")
            return

        # simpan referensi supaya tidak di-garbage-collected
        self.opened_forms.append(form_widget)

        # jika widget hasil load_ui, kadang tidak punya parent; set window flags jika perlu
        try:
            form_widget.setWindowFlags(form_widget.windowFlags())
        except Exception:
            pass

        # tampilkan
        try:
            form_widget.show()
            form_widget.raise_()
            form_widget.activateWindow()
        except Exception as e:
            print(f"[WARN] Gagal memfokuskan window: {e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Main()
    window.show()
    sys.exit(app.exec())
