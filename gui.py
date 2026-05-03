"""updated lab 1 for use in PyQT6"""
from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QLineEdit, QRadioButton, QButtonGroup,
                             QPushButton, QProgressBar)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIntValidator
import csv
import os
from datetime import datetime
from logic import VotingLogic


class VotingMenu(QMainWindow):
    """loose conversion from lab 10 tkinter"""

    # few different options for graphical bar - maybe a slider bar - progress bar display widget (QProgressBar Implemented)
    def __init__(self):
        super().__init__()
        self.logic = VotingLogic()
        self.setWindowTitle("Voting Interface")
        self.setFixedSize(400, 500)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # Voter ID
        # QIntValidator here can stand in for some error handling since it prevents invalid character entry on form
        self.id_input = QLineEdit()
        self.id_input.setValidator(QIntValidator(1, 99999))
        self.id_input.setPlaceholderText("Enter your ID number")
        layout.addWidget(QLabel("Voter ID:"))
        layout.addWidget(self.id_input)

        # candidate options/buttons
        layout.addWidget(QLabel("Candidates:"))
        self.candidate_group = QButtonGroup()

        self.cand1 = QRadioButton("1 - Isabella")
        self.cand2 = QRadioButton("2 - Genji")
        self.cand3 = QRadioButton("3 - Hannah")

        self.candidate_group.addButton(self.cand1, 1)
        self.candidate_group.addButton(self.cand2, 2)
        self.candidate_group.addButton(self.cand3, 3)

        layout.addWidget(self.cand1)
        layout.addWidget(self.cand2)
        layout.addWidget(self.cand3)

        # action buttons
        btn_layout = QHBoxLayout()
        self.vote_btn = QPushButton("VOTE")
        self.vote_btn.clicked.connect(self.cast_vote)
        self.clear_btn = QPushButton("CLEAR")
        self.clear_btn.clicked.connect(self.clear_form)
        btn_layout.addWidget(self.vote_btn)
        btn_layout.addWidget(self.clear_btn)
        layout.addLayout(btn_layout)

        # confirmation message
        self.msg_label = QLabel("")
        self.msg_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.msg_label)

        # results (added progress bars with qprog-bar as suggested)
        self.results_label = QLabel("Voting results appear here")
        self.results_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.results_label)

        # progress bars, representing percentages for each candidate's votes
        # Isabella's bar
        layout.addWidget(QLabel("Isabella:"))
        self.bar1 = QProgressBar()
        self.bar1.setRange(0, 100)
        self.bar1.setValue(0)
        self.bar1.setFormat("%v%")
        layout.addWidget(self.bar1)

        # Genji's bar
        layout.addWidget(QLabel("Genji:"))
        self.bar2 = QProgressBar()
        self.bar2.setRange(0, 100)
        self.bar2.setValue(0)
        self.bar2.setFormat("%v%")
        layout.addWidget(self.bar2)

        # Hannah's bar
        layout.addWidget(QLabel("Hannah:"))
        self.bar3 = QProgressBar()
        self.bar3.setRange(0, 100)
        self.bar3.setValue(0)
        self.bar3.setFormat("%v%")
        layout.addWidget(self.bar3)


    def show_message(self, text, color):
        """gui command - provide response to actions"""
        self.msg_label.setText(text)
        self.msg_label.setStyleSheet(f"color: {color}; font-weight: bold;")

    def has_voted(self, voter_id):
        """check if voter ID exists in votes.csv"""
        return self.logic.has_voted(voter_id)

    def record_vote(self, voter_id, candidate):
        """records vote to CSV file"""
        self.logic.record_vote(voter_id, candidate)

    def refresh_results(self):
        """display current vote counts - added percentage bars"""
        counts = self.logic.get_vote_counts()
        total = sum(counts.values())

        # update text summary
        self.results_label.setText(
            f"Isabella: {counts[1]}  |  Genji: {counts[2]}  |  Hannah: {counts[3]}  |  Total: {total}"
        )

        # update progress bars with percentage bars
        if total > 0:
            pct1 = int((counts[1] / total) * 100)
            pct2 = int((counts[2] / total) * 100)
            pct3 = int((counts[3] / total) * 100)
        else:
            pct1 = pct2 = pct3 = 0

        self.bar1.setValue(pct1)
        self.bar2.setValue(pct2)
        self.bar3.setValue(pct3)

    def cast_vote(self):
        """complete voting workflow"""
        id_text = self.id_input.text().strip()
        if not id_text:
            self.show_message("Please enter your Voter ID", "red")
            return

        try:
            voter_id = int(id_text)
        except ValueError:
            self.show_message("ID must be a number", "red")
            return

        # moved validation/voting to logic file
        success, message = self.logic.cast_vote(voter_id, self.candidate_group.checkedId())

        if success:
            self.show_message(message, "green")
            self.clear_form()
            self.refresh_results()
        else:
            self.show_message(message, "red")

    def clear_form(self):
        """clear out input fields"""
        self.id_input.clear()
        self.cand1.setChecked(False)
        self.cand2.setChecked(False)
        self.cand3.setChecked(False)