# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'edit_dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.6.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(175, 468)
        self.widget = QWidget(Dialog)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(10, 10, 150, 432))
        self.verticalLayout = QVBoxLayout(self.widget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.widget)
        self.label.setObjectName(u"label")

        self.verticalLayout.addWidget(self.label)

        self.cmbRegions = QComboBox(self.widget)
        self.cmbRegions.setObjectName(u"cmbRegions")

        self.verticalLayout.addWidget(self.cmbRegions)

        self.label_2 = QLabel(self.widget)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout.addWidget(self.label_2)

        self.txtYear = QLineEdit(self.widget)
        self.txtYear.setObjectName(u"txtYear")

        self.verticalLayout.addWidget(self.txtYear)

        self.label_3 = QLabel(self.widget)
        self.label_3.setObjectName(u"label_3")

        self.verticalLayout.addWidget(self.label_3)

        self.txtPopulation = QLineEdit(self.widget)
        self.txtPopulation.setObjectName(u"txtPopulation")

        self.verticalLayout.addWidget(self.txtPopulation)

        self.label_4 = QLabel(self.widget)
        self.label_4.setObjectName(u"label_4")

        self.verticalLayout.addWidget(self.label_4)

        self.txtPopulation_2 = QLineEdit(self.widget)
        self.txtPopulation_2.setObjectName(u"txtPopulation_2")

        self.verticalLayout.addWidget(self.txtPopulation_2)

        self.label_5 = QLabel(self.widget)
        self.label_5.setObjectName(u"label_5")

        self.verticalLayout.addWidget(self.label_5)

        self.txtPopulation_3 = QLineEdit(self.widget)
        self.txtPopulation_3.setObjectName(u"txtPopulation_3")

        self.verticalLayout.addWidget(self.txtPopulation_3)

        self.label_6 = QLabel(self.widget)
        self.label_6.setObjectName(u"label_6")

        self.verticalLayout.addWidget(self.label_6)

        self.txtPopulation_4 = QLineEdit(self.widget)
        self.txtPopulation_4.setObjectName(u"txtPopulation_4")

        self.verticalLayout.addWidget(self.txtPopulation_4)

        self.label_7 = QLabel(self.widget)
        self.label_7.setObjectName(u"label_7")

        self.verticalLayout.addWidget(self.label_7)

        self.txtPopulation_5 = QLineEdit(self.widget)
        self.txtPopulation_5.setObjectName(u"txtPopulation_5")

        self.verticalLayout.addWidget(self.txtPopulation_5)

        self.btnAdd = QPushButton(self.widget)
        self.btnAdd.setObjectName(u"btnAdd")

        self.verticalLayout.addWidget(self.btnAdd)

        self.btnCancel = QPushButton(self.widget)
        self.btnCancel.setObjectName(u"btnCancel")

        self.verticalLayout.addWidget(self.btnCancel)

        self.horizontalSpacer = QSpacerItem(46, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.verticalLayout.addItem(self.horizontalSpacer)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"\u0420\u0435\u0433\u0438\u043e\u043d", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"\u0413\u043e\u0434", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"\u0422\u0438\u043f \u043f\u043e\u0436\u0430\u0440\u0430", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043f\u043e\u0436\u0430\u0440\u043e\u0432", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"\u041f\u043b\u043e\u0449\u0430\u0434\u044c \u043f\u043e\u0436\u0430\u0440\u0430", None))
        self.label_6.setText(QCoreApplication.translate("Dialog", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043f\u043e\u0441\u0442\u0440\u0430\u0434\u0430\u0432\u0448\u0438\u0445", None))
        self.txtPopulation_4.setText("")
        self.label_7.setText(QCoreApplication.translate("Dialog", u"\u042d\u043a\u043e\u043d\u043e\u043c\u0438\u0447\u0435\u0441\u043a\u0438\u0439 \u0443\u0449\u0435\u0440\u0431", None))
        self.btnAdd.setText(QCoreApplication.translate("Dialog", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c", None))
        self.btnCancel.setText(QCoreApplication.translate("Dialog", u"\u041e\u0442\u043c\u0435\u043d\u0430", None))
    # retranslateUi

