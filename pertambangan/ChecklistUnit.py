# -*- coding: utf-8 -*-
from PySide6.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud_checklist_unit import ChecklistUnitCRUD
from database import Database

class FormChecklistUnit(QMainWindow):
    """Form untuk manajemen data Checklist Unit"""

    def __init__(self):
        super().__init__()
        self.crud = ChecklistUnitCRUD()
        self.db = Database()
        self.db.connect()
        self.selected_id = None
        self.load_ui()
        self.setup_connections()
        self.load_operators()
        self.load_data()

    def load_ui(self):
        """Load UI dari file .ui"""
        loader = QUiLoader()
        ui_file = QFile("FormChecklistUnit.ui")
        ui_file.open(QFile.ReadOnly)
        self.ui = loader.load(ui_file, self)
        ui_file.close()

        # Set sebagai central widget
        self.setCentralWidget(self.ui)
        self.setWindowTitle("Form Checklist Unit")

    def setup_connections(self):
        """Setup koneksi signal-slot untuk tombol"""
        try:
            # Koneksi tombol
            self.ui.btn_tambah.clicked.connect(self.tambah_data)
            self.ui.btn_ubah.clicked.connect(self.update_data)
            self.ui.btn_hapus.clicked.connect(self.hapus_data)

            # Jika ada tombol refresh
            if hasattr(self.ui, 'btn_refresh'):
                self.ui.btn_refresh.clicked.connect(self.load_data)

            # Koneksi tabel
            if hasattr(self.ui, 'table_checklist'):
                self.ui.table_checklist.cellClicked.connect(self.select_row)

        except AttributeError as e:
            print(f"[WARNING] Atribut tidak ditemukan: {e}")

    def load_operators(self):
        """Memuat daftar operator ke ComboBox"""
        try:
            # Ambil data operator dari database
            query = "SELECT id, ListUnit FROM operator ORDER BY ListUnit"
            operators = self.db.fetch_data(query)

            # Bersihkan combobox
            self.ui.cmb_operator.clear()

            # Tambahkan item kosong
            self.ui.cmb_operator.addItem("-- Pilih Operator --", None)

            # Tambahkan operator ke combobox
            for operator in operators:
                operator_id = operator[0]
                operator_name = operator[1]
                self.ui.cmb_operator.addItem(operator_name, operator_id)

            print(f"[OK] Berhasil memuat {len(operators)} operator")

        except Exception as e:
            print(f"[ERROR] Gagal memuat operator: {e}")
            QMessageBox.warning(self, "Peringatan",
                              "Gagal memuat daftar operator. Pastikan tabel 'operator' ada di database.")

    def load_data(self):
        """Memuat data dari database ke tabel"""
        try:
            data = self.crud.read_all()

            # Ambil referensi tabel
            table = self.ui.table_checklist if hasattr(self.ui, 'table_checklist') else self.ui.tableWidget

            table.setRowCount(0)

            for row_data in data:
                row_position = table.rowCount()
                table.insertRow(row_position)

                # ID
                table.setItem(row_position, 0, QTableWidgetItem(str(row_data[0])))
                # List Unit
                table.setItem(row_position, 1, QTableWidgetItem(str(row_data[1])))
                # Operator ID
                operator_id = row_data[2]

                # Ambil nama operator
                operator_name = self.get_operator_name(operator_id)
                table.setItem(row_position, 2, QTableWidgetItem(operator_name))

            print(f"[OK] Berhasil memuat {len(data)} data")
            self.clear_form()

        except Exception as e:
            print(f"[ERROR] Gagal memuat data: {e}")
            QMessageBox.critical(self, "Error", f"Gagal memuat data: {str(e)}")

    def get_operator_name(self, operator_id):
        """Mendapatkan nama operator berdasarkan ID"""
        try:
            if operator_id is None:
                return "-"

            query = "SELECT ListUnit FROM operator WHERE id = %s"
            result = self.db.fetch_one(query, (operator_id,))

            if result:
                return result[0]
            return f"ID: {operator_id}"
        except:
            return f"ID: {operator_id}"

    def tambah_data(self):
        """Menambah data baru ke database"""
        list_unit = self.ui.txt_list_unit.text().strip()
        operator_id = self.ui.cmb_operator.currentData()

        # Validasi input
        if not list_unit:
            QMessageBox.warning(self, "Peringatan", "List Unit harus diisi!")
            return

        if operator_id is None:
            QMessageBox.warning(self, "Peringatan", "Pilih operator terlebih dahulu!")
            return

        try:
            if self.crud.create(list_unit, operator_id):
                QMessageBox.information(self, "Sukses", "Data berhasil ditambahkan!")
                self.load_data()
            else:
                QMessageBox.critical(self, "Error", "Gagal menambah data!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan: {str(e)}")

    def update_data(self):
        """Mengupdate data yang dipilih"""
        if not self.selected_id:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diupdate!")
            return

        list_unit = self.ui.txt_list_unit.text().strip()
        operator_id = self.ui.cmb_operator.currentData()

        # Validasi input
        if not list_unit:
            QMessageBox.warning(self, "Peringatan", "List Unit harus diisi!")
            return

        if operator_id is None:
            QMessageBox.warning(self, "Peringatan", "Pilih operator terlebih dahulu!")
            return

        try:
            if self.crud.update(self.selected_id, list_unit, operator_id):
                QMessageBox.information(self, "Sukses", "Data berhasil diupdate!")
                self.load_data()
            else:
                QMessageBox.critical(self, "Error", "Gagal mengupdate data!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan: {str(e)}")

    def hapus_data(self):
        """Menghapus data yang dipilih"""
        if not self.selected_id:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return

        reply = QMessageBox.question(self, "Konfirmasi",
                                     "Apakah Anda yakin ingin menghapus data ini?",
                                     QMessageBox.Yes | QMessageBox.No)

        if reply == QMessageBox.Yes:
            try:
                if self.crud.delete(self.selected_id):
                    QMessageBox.information(self, "Sukses", "Data berhasil dihapus!")
                    self.load_data()
                else:
                    QMessageBox.critical(self, "Error", "Gagal menghapus data!")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Terjadi kesalahan: {str(e)}")

    def select_row(self, row):
        """Memilih baris dari tabel"""
        try:
            table = self.ui.table_checklist if hasattr(self.ui, 'table_checklist') else self.ui.tableWidget

            self.selected_id = int(table.item(row, 0).text())
            list_unit = table.item(row, 1).text()

            # Set text field
            self.ui.txt_list_unit.setText(list_unit)

            # Set combobox operator
            # Cari operator di combobox berdasarkan data di tabel
            data = self.crud.read_by_id(self.selected_id)
            if data:
                operator_id = data[2]
                # Cari index di combobox
                for i in range(self.ui.cmb_operator.count()):
                    if self.ui.cmb_operator.itemData(i) == operator_id:
                        self.ui.cmb_operator.setCurrentIndex(i)
                        break

            print(f"[OK] Data ID {self.selected_id} dipilih")

        except Exception as e:
            print(f"[ERROR] Gagal memilih data: {e}")

    def clear_form(self):
        """Mengosongkan form"""
        self.selected_id = None
        self.ui.txt_list_unit.clear()
        self.ui.cmb_operator.setCurrentIndex(0)

    def __del__(self):
        """Destructor"""
        if hasattr(self, 'db'):
            self.db.disconnect()
