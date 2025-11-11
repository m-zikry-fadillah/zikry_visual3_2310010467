# -*- coding: utf-8 -*-
from PySide6 import QtWidgets
from PySide6.QtGui import QStandardItemModel, QStandardItem
from crud_operator import crud
import os

class FormOperator(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super(FormOperator, self).__init__(parent)

        # Setup UI Manual (tanpa .ui file)
        self.setup_ui_manual()

        # Database
        self.db = crud()

        # Load data
        self.load_data()

    def setup_ui_manual(self):
        """Buat UI secara manual - GAMPANG!"""
        self.setWindowTitle("Form Operator")
        self.resize(500, 400)

        # Layout utama
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        # Form input - Horizontal layout lebih sederhana
        input_layout = QtWidgets.QHBoxLayout()
        label = QtWidgets.QLabel("Nama Operator:")
        self.txtNama = QtWidgets.QLineEdit()
        self.txtNama.setMinimumHeight(30)
        self.txtNama.setPlaceholderText("Ketik nama operator...")
        input_layout.addWidget(label)
        input_layout.addWidget(self.txtNama)
        layout.addLayout(input_layout)

        # Tombol-tombol
        btn_layout = QtWidgets.QHBoxLayout()

        self.btnTambah = QtWidgets.QPushButton("Tambah")
        self.btnTambah.clicked.connect(self.tambah_clicked)

        self.btnUbah = QtWidgets.QPushButton("Ubah")
        self.btnUbah.clicked.connect(self.ubah_clicked)

        self.btnHapus = QtWidgets.QPushButton("Hapus")
        self.btnHapus.clicked.connect(self.hapus_clicked)

        self.btnBersih = QtWidgets.QPushButton("Bersihkan")
        self.btnBersih.clicked.connect(self.clear_form)

        btn_layout.addWidget(self.btnTambah)
        btn_layout.addWidget(self.btnUbah)
        btn_layout.addWidget(self.btnHapus)
        btn_layout.addWidget(self.btnBersih)
        layout.addLayout(btn_layout)

        # Tabel
        self.tblOperator = QtWidgets.QTableWidget()
        self.tblOperator.setColumnCount(2)
        self.tblOperator.setHorizontalHeaderLabels(['ID', 'Nama'])
        self.tblOperator.setColumnWidth(0, 80)
        self.tblOperator.setColumnWidth(1, 380)
        self.tblOperator.clicked.connect(self.table_clicked)
        layout.addWidget(self.tblOperator)

        print("[OK] UI dibuat manual - 100% pasti jalan!")

    def load_data(self):
        """Load data dari database"""
        try:
            data = self.db.tampil()
            self.tblOperator.setRowCount(0)

            for row_data in data:
                row = self.tblOperator.rowCount()
                self.tblOperator.insertRow(row)
                self.tblOperator.setItem(row, 0, QtWidgets.QTableWidgetItem(str(row_data[0])))
                self.tblOperator.setItem(row, 1, QtWidgets.QTableWidgetItem(str(row_data[1])))

            print(f"[OK] Loaded {len(data)} data")
        except Exception as e:
            print(f"[ERROR] Load data: {e}")

    def tambah_clicked(self):
        """Tombol TAMBAH diklik"""
        nama = self.txtNama.text().strip()

        if not nama:
            QtWidgets.QMessageBox.warning(self, "Error", "Nama harus diisi!")
            return

        try:
            # INSERT data baru
            self.db.simpan("", nama, "", "")
            QtWidgets.QMessageBox.information(self, "Sukses", f"Data '{nama}' berhasil ditambahkan!")
            self.load_data()
            self.clear_form()
            print(f"[OK] Data '{nama}' berhasil ditambahkan")
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"Gagal: {e}")
            print(f"[ERROR] Tambah data: {e}")

    def ubah_clicked(self):
        """Tombol UBAH diklik"""
        row = self.tblOperator.currentRow()

        if row < 0:
            QtWidgets.QMessageBox.warning(self, "Error", "Pilih data yang akan diubah!")
            return

        id_val = self.tblOperator.item(row, 0).text()
        nama = self.txtNama.text().strip()

        if not nama:
            QtWidgets.QMessageBox.warning(self, "Error", "Nama harus diisi!")
            return

        try:
            # UPDATE data
            self.db.simpan(id_val, nama, "", "")
            QtWidgets.QMessageBox.information(self, "Sukses", f"Data berhasil diubah!")
            self.load_data()
            self.clear_form()
            print(f"[OK] Data ID {id_val} diubah")
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"Gagal: {e}")
            print(f"[ERROR] Ubah data: {e}")

    def hapus_clicked(self):
        """Tombol HAPUS diklik"""
        row = self.tblOperator.currentRow()

        if row < 0:
            QtWidgets.QMessageBox.warning(self, "Error", "Pilih data yang akan dihapus!")
            return

        id_val = self.tblOperator.item(row, 0).text()
        nama = self.tblOperator.item(row, 1).text()

        reply = QtWidgets.QMessageBox.question(
            self, 'Konfirmasi',
            f'Hapus data:\nID: {id_val}\nNama: {nama}?',
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
        )

        if reply == QtWidgets.QMessageBox.Yes:
            try:
                self.db.hapus(id_val)
                QtWidgets.QMessageBox.information(self, "Sukses", "Data berhasil dihapus!")
                self.load_data()
                self.clear_form()
                print(f"[OK] Data ID {id_val} dihapus")
            except Exception as e:
                QtWidgets.QMessageBox.critical(self, "Error", f"Gagal: {e}")
                print(f"[ERROR] Hapus data: {e}")

    def table_clicked(self):
        """Saat tabel diklik - isi form"""
        row = self.tblOperator.currentRow()
        if row >= 0:
            nama = self.tblOperator.item(row, 1).text()
            self.txtNama.setText(nama)

    def clear_form(self):
        """Bersihkan form"""
        self.txtNama.clear()
        self.tblOperator.clearSelection()


# Main Program
if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    window = FormOperator()
    window.show()
    sys.exit(app.exec())
