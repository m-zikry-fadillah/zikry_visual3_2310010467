# -*- coding: utf-8 -*-
from database import Database

class ChecklistUnitCRUD:
    """Class untuk operasi CRUD tabel checklistunit"""

    def __init__(self):
        self.db = Database()
        self.db.connect()

    def create(self, list_unit, operator_id):
        """
        Menambah data checklist unit baru
        Args:
            list_unit (str): Nama unit/daftar unit
            operator_id (int): ID operator
        Returns:
            bool: True jika berhasil, False jika gagal
        """
        query = "INSERT INTO checklistunit (ListUnit, operator_id) VALUES (%s, %s)"
        params = (list_unit, operator_id)
        return self.db.execute_query(query, params)

    def read_all(self):
        """
        Membaca semua data checklist unit
        Returns:
            list: List data checklist unit
        """
        query = "SELECT * FROM checklistunit ORDER BY id DESC"
        return self.db.fetch_data(query)

    def read_by_id(self, checklist_id):
        """
        Membaca data checklist unit berdasarkan ID
        Args:
            checklist_id (int): ID checklist
        Returns:
            tuple: Data checklist unit
        """
        query = "SELECT * FROM checklistunit WHERE id = %s"
        return self.db.fetch_one(query, (checklist_id,))

    def read_by_operator(self, operator_id):
        """
        Membaca data checklist unit berdasarkan operator
        Args:
            operator_id (int): ID operator
        Returns:
            list: List data checklist unit
        """
        query = "SELECT * FROM checklistunit WHERE operator_id = %s ORDER BY id DESC"
        return self.db.fetch_data(query, (operator_id,))

    def update(self, checklist_id, list_unit, operator_id):
        """
        Mengupdate data checklist unit
        Args:
            checklist_id (int): ID checklist yang akan diupdate
            list_unit (str): Nama unit/daftar unit baru
            operator_id (int): ID operator baru
        Returns:
            bool: True jika berhasil, False jika gagal
        """
        query = "UPDATE checklistunit SET ListUnit = %s, operator_id = %s WHERE id = %s"
        params = (list_unit, operator_id, checklist_id)
        return self.db.execute_query(query, params)

    def delete(self, checklist_id):
        """
        Menghapus data checklist unit
        Args:
            checklist_id (int): ID checklist yang akan dihapus
        Returns:
            bool: True jika berhasil, False jika gagal
        """
        query = "DELETE FROM checklistunit WHERE id = %s"
        return self.db.execute_query(query, (checklist_id,))

    def search(self, keyword):
        """
        Mencari data checklist unit berdasarkan keyword
        Args:
            keyword (str): Kata kunci pencarian
        Returns:
            list: List data yang sesuai
        """
        query = "SELECT * FROM checklistunit WHERE ListUnit LIKE %s ORDER BY id DESC"
        return self.db.fetch_data(query, (f"%{keyword}%",))

    def __del__(self):
        """Destructor untuk menutup koneksi database"""
        if hasattr(self, 'db'):
            self.db.disconnect()


# Test CRUD operations
if __name__ == "__main__":
    print("=== TEST CRUD CHECKLIST UNIT ===\n")

    crud = ChecklistUnitCRUD()

    # Test CREATE
    print("1. TEST CREATE")
    crud.create("Excavator PC200", 1)
    crud.create("Dump Truck HD785", 1)

    # Test READ ALL
    print("\n2. TEST READ ALL")
    all_data = crud.read_all()
    for row in all_data:
        print(f"ID: {row[0]}, ListUnit: {row[1]}, Operator ID: {row[2]}")

    # Test READ BY ID
    print("\n3. TEST READ BY ID")
    data = crud.read_by_id(1)
    if data:
        print(f"Data ID 1: {data}")

    # Test READ BY OPERATOR
    print("\n4. TEST READ BY OPERATOR")
    operator_data = crud.read_by_operator(1)
    print(f"Data operator ID 1: {len(operator_data)} records")

    # Test SEARCH
    print("\n5. TEST SEARCH")
    search_result = crud.search("Excavator")
    print(f"Hasil pencarian 'Excavator': {len(search_result)} records")

    print("\n=== TEST SELESAI ===")
