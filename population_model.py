from PySide6 import QtCore

class PopulationModel(QtCore.QAbstractTableModel):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

        self.rows = []
        self.regions = []

    def setRows(self, rows):
        self.rows = rows

    def setRegions(self, regions):
        self.regions = regions

    def data(self, index: QtCore.QModelIndex, role):
        if not index.isValid():
            return

        row = index.row()
        col = index.column()
        if role == QtCore.Qt.ItemDataRole.DisplayRole:
            if col == 0:
                region_title = self.regions[self.rows[row].region_id].title
                return region_title
            elif col == 1:
                return self.rows[row].year
            elif col == 2:
                return self.rows[row].population
            elif col == 3:
                return self.rows[row].god
            elif col == 4:
                return self.rows[row].S
            elif col == 5:
                return self.rows[row].Dppl
            elif col == 6:
                return self.rows[row].economy_dam
        elif role == QtCore.Qt.ItemDataRole.UserRole:
            return self.rows[row]

    def headerData(self, section: int, orientation: QtCore.Qt.Orientation, role: int = ...):
        if role == QtCore.Qt.ItemDataRole.DisplayRole:
            if orientation == QtCore.Qt.Orientation.Horizontal:
                return {
                    0: "Населенный пункт",
                    1: "Место пожара",
                    2: "Кол-во пожаров" ,
                    3: "Год",
                    4: "Средняя площадь пожара",
                    5: "Кол-во погибших",
                    6: "Экономический ущерб"
                }.get(section)
            elif orientation == QtCore.Qt.Orientation.Vertical:
                return

        return super().headerData(section, orientation, role)
    
    def rowCount(self, parent) -> int:
        return len(self.rows)
    
    def columnCount(self, parent) -> int:
        return 7
    