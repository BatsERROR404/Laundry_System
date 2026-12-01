import sys
import math

from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QComboBox, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QHBoxLayout,
    QFormLayout, QMessageBox
)

from Database import Database
from laundry import validate_weight, calculate_total, SERVICES, PRICE_PER_KG

class LaundryGUI(QWidget):
    def __init__(self):
        super().__init__()

        self.db = Database()

        self.setWindowTitle("Laundry Shop Management System")
        self.setGeometry(100, 100, 900, 600)

        self.create_interface()
        self.load_orders()

    def create_interface(self):
        layout = QVBoxLayout()

        title = QLabel("Laundry Shop Management System")
        layout.addWidget(title)

        form = QFormLayout()

        self.name_input = QLineEdit("")
        self.customer_id_input = QLineEdit()
        self.order_id_input = QLineEdit()

        self.service_input = QComboBox()
        self.service_input.addItems(list(SERVICES))

        self.weight_input = QLineEdit()

        form.addRow("Customer Name:", self.name_input)
        form.addRow("Customer ID:", self.customer_id_input)
        form.addRow("Order ID:", self.order_id_input)
        form.addRow("Service:", self.service_input)
        form.addRow("Weight (kg):", self.weight_input)

        layout.addLayout(form)

        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "Order ID", "Customer Name", "Customer ID",
            "Service", "Weight", "Price/KG", "Total"
        ])

        self.table.cellClicked.connect(self.select_order)
        layout.addWidget(self.table)

        buttons = QHBoxLayout()

        add_button = QPushButton("Add Order")
        update_button = QPushButton("Update Order")
        delete_button = QPushButton("Delete Order")
        clear_button = QPushButton("Clear Fields")

        add_button.clicked.connect(self.add_order)
        update_button.clicked.connect(self.update_order)
        delete_button.clicked.connect(self.delete_order)
        clear_button.clicked.connect(self.clear_fields)

        buttons.addWidget(add_button)
        buttons.addWidget(update_button)
        buttons.addWidget(delete_button)
        buttons.addWidget(clear_button)

        layout.addLayout(buttons)
        self.setLayout(layout)

    def load_orders(self):
        self.table.setRowCount(0)

        for order in self.db.view_orders():
            row = self.table.rowCount()
            self.table.insertRow(row)

            for column, value in enumerate(order):
                self.table.setItem(
                    row, column, QTableWidgetItem(str(value))
                )

    def add_order(self):
        name = self.name_input.text().strip()
        customer_id = self.customer_id_input.text().strip()
        order_id = self.order_id_input.text().strip()
        service = self.service_input.currentText()

        try:
            weight = float(self.weight_input.text())

            if not name or not customer_id or not order_id:
                raise ValueError("Please complete all customer information.")

            if not math.isfinite(weight) or not validate_weight(weight):
                raise ValueError("Weight must be greater than 0 and at most 50 kg.")

            total = calculate_total(weight)

            order = {
                "customer_name": name,
                "customer_id": customer_id,
                "order_id": order_id,
                "service": service,
                "weight": weight,
                "price_per_kg": PRICE_PER_KG,
                "total": total
            }

            self.db.add_order(order)
            self.load_orders()
            self.clear_fields()

            QMessageBox.information(
                self, "Success", "Laundry order added successfully!"
            )

        except ValueError as error:
            QMessageBox.warning(self, "Invalid Input", str(error))

        except Exception as error:
            QMessageBox.warning(self, "Database Error", str(error))

    def select_order(self, row, column):
        self.order_id_input.setText(self.table.item(row, 0).text())
        self.name_input.setText(self.table.item(row, 1).text())
        self.customer_id_input.setText(self.table.item(row, 2).text())
        self.service_input.setCurrentText(self.table.item(row, 3).text())
        self.weight_input.setText(self.table.item(row, 4).text())

    def update_order(self):
        row = self.table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self, "No Selection", "Please select an order first."
            )
            return

        order_id = self.table.item(row, 0).text()
        name = self.name_input.text().strip()
        customer_id = self.customer_id_input.text().strip()
        service = self.service_input.currentText()

        try:
            weight = float(self.weight_input.text())

            if not name or not customer_id:
                raise ValueError("Please complete all customer information.")

            if not math.isfinite(weight) or not validate_weight(weight):
                raise ValueError("Weight must be greater than 0 and at most 50 kg.")

            updated = self.db.update_order(
                order_id, name, customer_id, service, weight
            )

            if updated:
                self.load_orders()
                self.clear_fields()
                QMessageBox.information(
                    self, "Success", "Laundry order updated successfully!"
                )
            else:
                QMessageBox.warning(
                    self, "Not Found", "The selected order was not found."
                )

        except ValueError as error:
            QMessageBox.warning(self, "Invalid Input", str(error))

    def delete_order(self):
        row = self.table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self, "No Selection", "Please select an order first."
            )
            return

        order_id = self.table.item(row, 0).text()

        confirm = QMessageBox.question(
            self, "Confirm Deletion",
            "Are you sure you want to delete this order?"
        )   

        if confirm == QMessageBox.StandardButton.Yes:
            if self.db.delete_order(order_id):
                self.load_orders()
                self.clear_fields()
                QMessageBox.information(
                    self, "Success", "Laundry order deleted successfully!"
                )

    def clear_fields(self):
        self.name_input.clear()
        self.customer_id_input.clear()
        self.order_id_input.clear()
        self.service_input.setCurrentIndex(0)
        self.weight_input.clear()
        self.table.clearSelection()

    def closeEvent(self, event):
        self.db.close()
        event.accept()


app = QApplication(sys.argv)
window = LaundryGUI()
window.show()
sys.exit(app.exec())