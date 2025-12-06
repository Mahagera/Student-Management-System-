from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication, QLabel, QWidget, QGridLayout, QLineEdit,
    QMainWindow, QPushButton, QTableWidget, QTableWidgetItem,
    QDialog, QVBoxLayout, QComboBox, QToolBar, QStatusBar, QMessageBox
)
from PyQt6.QtGui import QAction, QIcon
import sys
import sqlite3
import mysql.connector


class DatabaseConnection:
    def __init__(self,host="localhost", user="root",
                 password="Kisika121314@", database="school"):
        self.host=host
        self.user=user
        self.password=password
        self.database=database

    def connect(self):
        connection = mysql.connector.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database
        )
        return connection


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student management system")
        self.setMinimumSize(800,600)

        file_menu_item = self.menuBar().addMenu("&File")
        help_menu_item = self.menuBar().addMenu("&Help")
        edit_menu_item=self.menuBar().addMenu("Edit")



        add_student_action = QAction(QIcon("icons/download.png"), "Add student", self)
        add_student_action.triggered.connect(self.insert)
        file_menu_item.addAction(add_student_action)

        about_action = QAction("About", self)
        help_menu_item.addAction(about_action)
        about_action.setMenuRole(QAction.MenuRole.NoRole)
        about_action.triggered.connect(self.about)


        search_action=QAction(QIcon("icons/download (1).png"), "Search", self)
        edit_menu_item.addAction(search_action)
        search_action.triggered.connect(self.search)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("Id", "Name", "Course", "Mobile"))
        self.setCentralWidget(self.table)

        toolbar=QToolBar()
        toolbar.setMovable(True)
        self.addToolBar(toolbar)
        toolbar.addAction(add_student_action)
        toolbar.addAction(search_action)

        self.statusbar=QStatusBar()
        self.setStatusBar(self.statusbar)


        self.table.cellClicked.connect(self.cell_clicked)



    def cell_clicked(self):
        edit_button =QPushButton("Edit record")
        edit_button.clicked.connect(self.edit)

        delete_button = QPushButton("Delete record")
        delete_button.clicked.connect(self.delete)

        children = self.findChildren(QPushButton)
        if children:
            for child in children:
                self.statusbar.removeWidget(child)


        self.statusbar.addWidget(edit_button)
        self.statusbar.addWidget(delete_button)











    def load_data(self):
        connection = DatabaseConnection().connect()
        cursor =connection.cursor()
        cursor.execute("SELECT * FROM students")
        result=cursor.fetchall()

        self.table.setRowCount(0)
        for row_number, row_data in enumerate(result):
            self.table.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                self.table.setItem(row_number, column_number,
                                   QTableWidgetItem(str(data)))
        connection.close()

    def insert(self):
        dialog = InsertDialog()
        dialog.exec()


    def search(self):
        dialog=SearchDialogue()
        dialog.exec()

    def edit(self):
        dialogue=EditDialogue()
        dialogue.exec()


    def delete(self):
        dialogue=DeleteDialogue()
        dialogue.exec()

    def about(self):
        dialog=AboutDialoge()
        dialog.exec()


class AboutDialoge(QMessageBox):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("About")
        content="This app was created by Mahagera kisika to feel how python work"
        self.setText(content)



# refresh table after insert
class EditDialogue(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Update student data")
        self.setFixedWidth(300)
        self.setFixedHeight(300)

        layout = QVBoxLayout()

        index=mainWindow.table.currentRow()
        student_name = mainWindow.table.item(index, 1)

        self.student_id =mainWindow.table.item(index, 0).text()

        self.student_name = QLineEdit(student_name.text() if student_name else "")
        self.student_name.setPlaceholderText("Name")
        layout.addWidget(self.student_name)

        name_course =mainWindow.table.item(index, 2).text()
        self.course = QComboBox()
        self.course.addItems(["Math", "Biology", "Physics", "Astronomy"])
        self.course.setCurrentText(name_course)
        layout.addWidget(self.course)

        mobile_number=mainWindow.table.item(index, 3).text()
        self.mobile = QLineEdit(mobile_number)
        self.mobile.setPlaceholderText("Mobile number")
        layout.addWidget(self.mobile)

        add_button = QPushButton("Update")
        add_button.clicked.connect(self.update_student)
        layout.addWidget(add_button)

        self.setLayout(layout)


    def update_student(self):
        connection=DatabaseConnection().connect()
        cursor=connection.cursor()
        cursor.execute("UPDATE students SET name =%s, "
                       "course=%s, mobile=%s WHERE id =%s",
                       (self.student_name.text(),
                        self.course.itemText(self.course.currentIndex()),
                        self.mobile.text(),
                        int(self.student_id)))

        connection.commit()
        cursor.close()
        connection.close()
        #refresh the table
        mainWindow.load_data()



class DeleteDialogue(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Delete Student Data")

        layout = QVBoxLayout()

        confirmation = QLabel("Are you sure you want to delete?")
        yes = QPushButton("Yes")
        no = QPushButton("No")



        layout.addWidget(confirmation)
        layout.addWidget(yes)
        layout.addWidget(no)
        self.setLayout(layout)

        yes.clicked.connect(self.delete_student)

    def delete_student(self):
        index=mainWindow.table.currentRow()
        student_id=mainWindow.table.item(index, 0).text()


        connection=DatabaseConnection().connect()
        cursor=connection.cursor()
        cursor.execute("DELETE FROM  students WHERE id=%s", (student_id, ))
        connection.commit()
        cursor.close()
        connection.close()
        mainWindow.load_data()

        self.close()

        confirm_message =QMessageBox()
        confirm_message.setWindowTitle("Success")
        confirm_message.setText("Record  has been delete successfully")
        confirm_message.exec()






class InsertDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Insert student data")
        self.setFixedWidth(300)
        self.setFixedHeight(300)

        layout = QVBoxLayout()

        self.student_name = QLineEdit()
        self.student_name.setPlaceholderText("Name")
        layout.addWidget(self.student_name)

        self.course = QComboBox()
        self.course.addItems(["Math", "Biology", "Physics", "Astronomy"])
        layout.addWidget(self.course)

        self.mobile = QLineEdit()
        self.mobile.setPlaceholderText("Mobile number")
        layout.addWidget(self.mobile)

        add_button = QPushButton("Add student")
        add_button.clicked.connect(self.add_student)
        layout.addWidget(add_button)

        self.setLayout(layout)

    def add_student(self):
        name = self.student_name.text()
        course = self.course.currentText()
        mobile = self.mobile.text()

        connection=DatabaseConnection().connect()
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO students(name, course, mobile) VALUES (%s, %s, %s)",
            (name, course, mobile)
        )
        connection.commit()
        connection.close()

        self.close()

class SearchDialogue(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Search students")
        self.setFixedHeight(300)
        self.setFixedWidth(300)



        layout=QVBoxLayout()
        self.student_name=QLineEdit()
        self.student_name.setPlaceholderText("Name")
        layout.addWidget(self.student_name)

        add_button=QPushButton("Search")
        add_button.clicked.connect(self.search)
        layout.addWidget(add_button)

        self.setLayout(layout)


    def search(self):
        name=self.student_name.text()
        connection=DatabaseConnection().connect()
        cursor=connection.cursor()
        cursor.execute("SELECT * FROM students WHERE name=%s",
                                (name,))

        result=cursor.fetchall()
        row=list(result)
        print(row)
        items=mainWindow.table.findItems(name, Qt.MatchFlag.MatchFixedString)
        for item in items:
            print(item)
            mainWindow.table.item(item.row(),1).setSelected(True)

        cursor.close()
        connection.close()







app = QApplication(sys.argv)
mainWindow = MainWindow()
mainWindow.show()
mainWindow.load_data()
sys.exit(app.exec())
