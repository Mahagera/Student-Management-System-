
from PyQt6.QtWidgets import (QApplication,
                             QWidget,
                             QLabel, QLineEdit,
                             QComboBox, QGridLayout,
                             QPushButton, QMainWindow, QTableWidget, QTableWidgetItem)


import sys
from  PyQt6.QtGui import  QAction
import sqlite3




class DatabaseData(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Demo management")


        file_place=self.menuBar().addMenu("&File")
        help_place=self.menuBar().addMenu("&Help")


        add_student_data=QAction("Add student data", self)
        file_place.addAction(add_student_data)

        add_about_data=QAction("Add about", self)
        help_place.addAction(add_about_data)


        self.table=QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("Id", "Name", "Course", "Mobile"))
        self.setCentralWidget(self.table)




    def load_table(self):
        connection=sqlite3.connect("database.db")
        self.table.setRowCount(0)
        result=connection.execute("select * from students")
        for row_number , raw_data in enumerate(result):
            self.table.insertRow(row_number)
            for column_number , data in enumerate(raw_data):
                self.table.setItem(row_number, column_number,
                                   QTableWidgetItem(str(data)))
        connection.close()












app=QApplication(sys.argv)
database=DatabaseData()
database.show()
database.load_table()
sys.exit(app.exec())




