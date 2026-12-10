import sys
from PySide6 import QtCore, QtGui, QtWidgets
from fractions import Fraction

# This class defines the entire user interface, and most of the logic is done within it
class Interface(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        # This is used to space the elements of the matrix far from each other when displaying it
        self.longest = 0

        # The matrix being operated on
        self.matrix = [[0]]

        # Sets the overall theme: dark grey background, white text
        self.setStyleSheet("background: #262626; color: #FFFFFF;")

        # Each of these sections is a UI element.  The next two are the input box and its' label
        self.matrixInput = QtWidgets.QTextEdit(self)
        self.matrixInput.move(20,20)
        self.matrixInput.resize(380,180)
        self.matrixInput.setStyleSheet("background: #363636;")
        # Allows key presses to be detected
        self.matrixInput.installEventFilter(self)

        self.matrixInputLabel = QtWidgets.QLabel("Input Matrix as LaTeX",self)
        self.matrixInputLabel.move(150,0)
        
        # The next three variables are the three buttons that are initially visible
        self.RREFButton = QtWidgets.QPushButton("RREF",self)
        self.RREFButton.move(20,220)
        self.RREFButton.setStyleSheet("background: #363636;")
        self.RREFButton.clicked.connect(lambda: self.findRREF(0))

        self.REFButton = QtWidgets.QPushButton("REF",self)
        self.REFButton.move(170,220)
        self.REFButton.setStyleSheet("background: #363636;")
        self.REFButton.clicked.connect(lambda: self.findREF(0))

        self.manualButton = QtWidgets.QPushButton("Manual",self)
        self.manualButton.move(320,220)
        self.manualButton.clicked.connect(self.toggleManualUI)
        self.manualButton.setStyleSheet("background: #363636;")
        
        # The next four are the options that appear when selecting "manual"
        self.sortButton = QtWidgets.QPushButton("Sort", self)
        self.sortButton.move(320,250)
        self.sortButton.setStyleSheet("background: #363636;")
        self.sortButton.hide()
        self.sortButton.clicked.connect(lambda: self.sortMatrix(0, len(self.matrix) - 1))

        self.swapUIButton = QtWidgets.QPushButton("Swap", self)
        self.swapUIButton.move(220,250)
        self.swapUIButton.setStyleSheet("background: #363636;")
        self.swapUIButton.hide()
        self.swapUIButton.clicked.connect(self.toggleSwapUI)

        self.addUIButton = QtWidgets.QPushButton("Add", self)
        self.addUIButton.move(120,250)
        self.addUIButton.setStyleSheet("background: #363636;")
        self.addUIButton.hide()
        self.addUIButton.clicked.connect(self.toggleAddUI)

        self.multUIButton = QtWidgets.QPushButton("Multiply", self)
        self.multUIButton.move(20,250)
        self.multUIButton.setStyleSheet("background: #363636;")
        self.multUIButton.hide()
        self.multUIButton.clicked.connect(self.toggleMultUI)

        # The next four are the elements that make up the swap menu
        self.swapLabel = QtWidgets.QLabel("row                      with row", self)
        self.swapLabel.move(110,285)
        self.swapLabel.hide()

        self.toSwap = QtWidgets.QLineEdit(self)
        self.toSwap.resize(60,25)
        self.toSwap.move(135,280)
        self.toSwap.setStyleSheet("background: #363636;")
        self.toSwap.hide()
        self.toSwap.setText("0")

        self.toSwapWith = QtWidgets.QLineEdit(self)
        self.toSwapWith.resize(60,25)
        self.toSwapWith.move(255,280)
        self.toSwapWith.setStyleSheet("background: #363636;")
        self.toSwapWith.hide()
        self.toSwapWith.setText("0")

        self.swapButton = QtWidgets.QPushButton("Swap", self)
        self.swapButton.move(20,280)
        self.swapButton.setStyleSheet("background: #363636;")
        self.swapButton.hide()
        self.swapButton.clicked.connect(lambda: self.swapRows(self.toSwap.text(), self.toSwapWith.text()))
        
        # The next five are the elements that make up the add menu
        self.addLabel = QtWidgets.QLabel("of row                    to row", self)
        self.addLabel.move(165,285)
        self.addLabel.hide()

        self.addAmount = QtWidgets.QLineEdit(self)
        self.addAmount.resize(60,25)
        self.addAmount.move(105,280)
        self.addAmount.setStyleSheet("background: #363636;")
        self.addAmount.hide()
        self.addAmount.setText("0")

        self.toAdd = QtWidgets.QLineEdit(self)
        self.toAdd.resize(60,25)
        self.toAdd.move(200,280)
        self.toAdd.setStyleSheet("background: #363636;")
        self.toAdd.hide()
        self.toAdd.setText("0")

        self.toAddTo = QtWidgets.QLineEdit(self)
        self.toAddTo.resize(60,25)
        self.toAddTo.move(305,280)
        self.toAddTo.setStyleSheet("background: #363636;")
        self.toAddTo.hide()
        self.toAddTo.setText("0")

        self.addButton = QtWidgets.QPushButton("Add", self)
        self.addButton.move(20,280)
        self.addButton.setStyleSheet("background: #363636;")
        self.addButton.hide()
        self.addButton.clicked.connect(lambda: self.addElements(self.addAmount.text(), self.toAdd.text(), self.toAddTo.text()))

        # The next four are the elements that make up the multiply menu
        self.multLabel = QtWidgets.QLabel("row                      by", self)
        self.multLabel.move(110,285)
        self.multLabel.hide()

        self.toMult = QtWidgets.QLineEdit(self)
        self.toMult.resize(60,25)
        self.toMult.move(135,280)
        self.toMult.setStyleSheet("background: #363636;")
        self.toMult.hide()
        self.toMult.setText("0")

        self.toMultBy = QtWidgets.QLineEdit(self)
        self.toMultBy.resize(60,25)
        self.toMultBy.move(220,280)
        self.toMultBy.setStyleSheet("background: #363636;")
        self.toMultBy.hide()
        self.toMultBy.setText("0")

        self.multButton = QtWidgets.QPushButton("Multiply", self)
        self.multButton.move(20,280)
        self.multButton.setStyleSheet("background: #363636;")
        self.multButton.hide()
        self.multButton.clicked.connect(lambda: self.multElements(self.toMultBy.text(), self.toMult.text()))

        # The next four elements are for the two types of output
        self.outputAsMatrix = QtWidgets.QLabel("", self)
        self.outputAsMatrix.resize(380,360)
        self.outputAsMatrix.move(20,330)
        self.outputAsMatrix.setStyleSheet("background: #363636")

        self.outputAsLaTeX = QtWidgets.QLabel("", self)
        # Lets you select the output text so you can copy it
        self.outputAsLaTeX.setTextInteractionFlags(QtCore.Qt.TextInteractionFlag.TextSelectableByMouse)
        self.outputAsLaTeX.resize(380,360)
        self.outputAsLaTeX.move(420,330)
        self.outputAsLaTeX.setStyleSheet("background: #363636")

        self.outputAsMatrixLabel = QtWidgets.QLabel("Output - Matrix", self)
        self.outputAsMatrixLabel.move(170,305)

        self.outputAsLaTeXLabel = QtWidgets.QLabel("Output - LaTeX", self)
        self.outputAsLaTeXLabel.move(565,305)

        # The section that tells the user how to use the program is displayed in a label in the top right
        self.tutorialLabel = QtWidgets.QLabel("""            How to Use:
        
            Input LaTex code for a matrix (e.g. 1 & 0 // 0 & 1).
            Select REF, RREF, or Manual.
            REF and RREF will immediately output the REF or RREF of
            the matrix provided.
            Selecting Manual will open four options: Multiply, Add,
            Swap, and Sort.
            Selecting one of these options will open a further interface
            asking for several parameters.
            Multiply takes two inputs x, y and multiplies row x by y.
            Add takes three inputs x, y, z and adds x of row y to row z.
            Swap takes two inputs x, y and swaps row x with row y.
            Sort puts all rows in order by the position of their pivot.
            
            Output is provided as both a matrix and copiable LaTeX.""", self)
        self.tutorialLabel.resize(380,280)
        self.tutorialLabel.move(420,20)
        self.tutorialLabel.setStyleSheet("background: #363636")

    # Detects when the enter/return key is pressed on the matrix input box
    def eventFilter(self, widget, event):
        if event.type() == QtCore.QEvent.KeyPress and widget is self.matrixInput:
            if event.key() == QtCore.Qt.Key_Return:
                self.matrix = self.parseFromLaTeX(widget.toPlainText())
                self.outputThings()
                return True
            return False

    # Toggles the four buttons that appear when pressing Manual
    def toggleManualUI(self):
        # If closing the UI, also close any sub-UIs
        if self.multButton.isVisible():
            self.toggleMultUI()
        elif self.addButton.isVisible():
            self.toggleAddUI()
        elif self.swapButton.isVisible():
            self.toggleSwapUI()
        self.sortButton.setVisible(not self.sortButton.isVisible())
        self.swapUIButton.setVisible(not self.swapUIButton.isVisible())
        self.addUIButton.setVisible(not self.addUIButton.isVisible())
        self.multUIButton.setVisible(not self.multUIButton.isVisible())

    # Toggles the options that appear when pressing Swap
    def toggleSwapUI(self):
        # Disable the Add or Multiply UIs if they exist
        self.addButton.hide()
        self.addLabel.hide()
        self.addAmount.hide()
        self.toAdd.hide()
        self.toAddTo.hide()
        self.multButton.hide()
        self.multLabel.hide()
        self.toMult.hide()
        self.toMultBy.hide()
        # Toggle the Swap UI
        self.swapButton.setVisible(not self.swapButton.isVisible())
        self.swapLabel.setVisible(not self.swapLabel.isVisible())
        self.toSwap.setVisible(not self.toSwap.isVisible())
        self.toSwapWith.setVisible(not self.toSwapWith.isVisible())

    # Toggles the options that appear when pressing Add
    def toggleAddUI(self):
        # Disable the Swap or Multiply UIs if they exist
        self.swapButton.hide()
        self.swapLabel.hide()
        self.toSwap.hide()
        self.toSwapWith.hide()
        self.multButton.hide()
        self.multLabel.hide()
        self.toMult.hide()
        self.toMultBy.hide()
        # Toggle the Add UI
        self.addButton.setVisible(not self.addButton.isVisible())
        self.addLabel.setVisible(not self.addLabel.isVisible())
        self.addAmount.setVisible(not self.addAmount.isVisible())
        self.toAdd.setVisible(not self.toAdd.isVisible())
        self.toAddTo.setVisible(not self.toAddTo.isVisible())

    # Toggles the options that appear when pressing Multiply
    def toggleMultUI(self):
        # Disable the Add or Swap UIs if they exist
        self.addButton.hide()
        self.addLabel.hide()
        self.addAmount.hide()
        self.toAdd.hide()
        self.toAddTo.hide()
        self.swapButton.hide()
        self.swapLabel.hide()
        self.toSwap.hide()
        self.toSwapWith.hide()
        # Toggle the Multiply UI
        self.multButton.setVisible(not self.multButton.isVisible())
        self.multLabel.setVisible(not self.multLabel.isVisible())
        self.toMult.setVisible(not self.toMult.isVisible())
        self.toMultBy.setVisible(not self.toMultBy.isVisible())

    # Takes a String of LaTeX code representing a matrix and turns it into a 2d list that also represents that matrix
    def parseFromLaTeX(self, input):
        output = [[]]
        # This String is used to process numbers, as if a number has multiple digits it needs to count as the same element
        # This is done by, while scanning through the String, taking each digit between & or \\ symbols and adding it onto num
        # num is then parsed to an int when reaching & or \\, or when reaching the end of the matrix
        # It starts as 0 since parsing to an int removes leading 0s and an empty space between & or \\ should be treated as 0
        num = "0"
        # Tracks the row of our matrix we are currently adding elements to
        row = 0
        # Since we scan through the input String character by character and LaTeX for newline is \\, this tells us if we are on the first or second \
        onNewLine = False
        if type(input) is str:
            for i in input:
                # Make sure the character is actually a number, and concatenate it onto num if it is
                try:
                    int(i)
                    num += i
                # If it isn't a character, check if it is -, &, or \, and completely ignore it if it is not
                except:
                    # - denotes a negative number if no numbers have come before it
                    if i == '-' and len(num) == 1:
                        num = "-" + num
                    # & denotes the end of a matrix element
                    elif i == '&':
                        output[row].append(int(num))
                        num = "0"
                    # \\ denotes the end of a line, so we create a new line upon reaching our second \
                    elif i == '\\':
                        if onNewLine == True:
                            output[row].append(int(num))
                            num = "0"
                            output.append([])
                            row += 1
                        onNewLine = not onNewLine
        # Append the last number, which would not have been appended earlier due to no & or \\ after it  
        output[row].append(int(num))
        # Fill all empty space with 0 so all rows are the same length
        longestRow = 0
        for i in range(len(output)):
            if len(output[longestRow]) < len(output[i]):
                longestRow = i
        for i in output:
            if len(i) < len(output[longestRow]):
                for j in range(len(output[longestRow]) - len(i)):
                    i.append(0)
        return output

    # Takes a 2d list as an input and outputs a String that can be used to display it
    def matrixFromList(self, input):
        output = ""
        # Runs once per row
        for i in range(len(input)):
            output += "["
            # Runs once per element
            for j in input[i]:
                # Runs once per digit in the longest element and puts spaces around the current element such that each column is aligned
                # This can be done because the font used is monospaced
                if type(j) is int:
                    for k in range(self.longest - len(f"{j}") + 1):
                        output += " "
                    output += f"{j}"
                    for k in range(self.longest - len(f"{j}") + 1):
                        output += " "
                elif type(j) is Fraction:
                    ratio = j.as_integer_ratio()
                    for k in range(self.longest - len(f"{ratio[0]}/{ratio[1]}") + 1):
                        output += " "
                    output += f"{ratio[0]}/{ratio[1]}"
                    for k in range(self.longest - len(f"{ratio[0]}/{ratio[1]}") + 1):
                        output += " "
            output += "]\n"
        return output

    # Takes a 2d list as an input and outputs the LaTeX code to form its matrix in String form
    def LaTeXFromList(self, input):
        output = ""
        for i in range(len(input)):
            for j in range(len(input[i])):
                if type(input[i][j]) is int:
                    output += f"{input[i][j]}"
                elif type(input[i][j]) is Fraction:
                    ratio = input[i][j].as_integer_ratio()
                    output += f"\\frac{{{ratio[0]}}}{{{ratio[1]}}}"
                # Place an & between each element
                if j != len(input[i]) - 1:
                    output += " & "
            # Place a \\ and a newline at the end of each row
            if i != len(input) - 1:
                output += " \\\\\n"
        return output

    # A row operation that adds some amount of row add to row addTo
    def addElements(self, amount, add, addTo):
        # Turn the String inputs into Ints and Floats
        # Can't be done in the .connect because lambdas can't have conditionals
        try:
            amount = float(amount)
            add = int(add)
            addTo = int(addTo)
            # Check if the rows actually exist
            if add < len(self.matrix) and addTo < len(self.matrix):
                for i in range(len(self.matrix[add])):
                    # Parse the new value as a fraction, then check if it has an integer value
                    # This is easier than handling integers and fractions separately
                    # limit_denominator limits the denominator of the fraction to a large enough value that it will realistically never be reached, but small enough to round away floating point errors
                    temp = self.matrix[addTo][i]
                    temp2 = self.matrix[add][i]
                    if type(amount) is Fraction:
                        amount = amount.as_integer_ratio()[0] / amount.as_integer_ratio()[1]
                    if type(temp2) is Fraction:
                        temp2 = temp2.as_integer_ratio()[0] / temp2.as_integer_ratio()[1]
                    # Add the two rows together
                    # Has different behaviour for fractional elements and integer elements
                    if type(temp) is int:
                        temp = Fraction.from_float(temp + amount * self.matrix[add][i]).limit_denominator()
                    elif type(temp) is Fraction:
                        temp = Fraction.from_float(temp.as_integer_ratio()[0] / temp.as_integer_ratio()[1] + amount * temp2).limit_denominator()
                    if type(temp) is Fraction:
                        if temp.is_integer():
                            temp = temp.__floor__()
                    self.matrix[addTo][i] = temp
                self.outputThings()
        except:
            pass

    # A row operation that multiplies a row by some amount
    def multElements(self, amount, row):
        try:
            amount = float(amount)
            row = int(row)
            # Check if the rows actually exist
            if row < len(self.matrix):
                for i in range(len(self.matrix[row])):
                    # Parse as a fraction first, then check, for the same reason as addElements
                    temp = self.matrix[row][i]
                    if type(amount) is Fraction:
                        amount = amount.as_integer_ratio()[0] / amount.as_integer_ratio()[1]
                    # Multiply the row by the amount
                    # Has different behaviour for fractional elements and integer elements
                    if type(temp) is int:
                        temp = Fraction.from_float(temp * amount).limit_denominator()
                    elif type(temp) is Fraction:
                        temp = Fraction.from_float(temp.as_integer_ratio()[0] / temp.as_integer_ratio()[1] * amount).limit_denominator()
                    if type(temp) is Fraction:
                        if temp.is_integer():
                            temp = temp.__floor__()
                    self.matrix[row][i] = temp
                self.outputThings()
        except:
            pass

    # Swaps row1 with row2
    def swapRows(self, row1, row2):
        try:
            row1 = int(row1)
            row2 = int(row2)
            # Check if the rows actually exist
            if row1 < len(self.matrix) and row2 < len(self.matrix):
                # Swap the two rows
                self.matrix[row1], self.matrix[row2] = self.matrix[row2], self.matrix[row1]
                self.outputThings()
        except:
            pass

    # Sorts the matrix in order of the position of the first nonzero element in each row, using a slightly modified quick sort
    # Rows composed of only zero are placed on the bottom
    def sortMatrix(self, low, high):
        if low < high:
            center = self.partition(low, high)
            self.sortMatrix(low, center - 1)
            self.sortMatrix(center + 1, high)
        else:
            self.outputThings()

    # The partition method used in the quick sort
    def partition(self, low, high):
        center = self.firstNonZero(self.matrix[high])
        i = low
        for j in range(low, high):
            if self.firstNonZero(self.matrix[j]) <= center:
                self.matrix[i], self.matrix[j] = self.matrix[j], self.matrix[i]
                i += 1
        self.matrix[i], self.matrix[high] = self.matrix[high], self.matrix[i]
        return i

    # A method that gets the position of the first nonzero element in a row, used in sort, REF, and RREF
    def firstNonZero(self, row):
        for i in range(len(row)):
            if row[i] != 0:
                return i
        return sys.maxsize

    # Finds and outputs the REF of the matrix
    def findREF(self, row):
        # Sort the rows that have not been operated on, ensuring the next row always has the leftmost remaining pivot
        self.sortMatrix(row, len(self.matrix) - 1)
        if row < len(self.matrix):
            # Check to make sure the row is not all zero
            if self.firstNonZero(self.matrix[row]) != sys.maxsize:
                # Iterate through every element below the pivot in its column, and perform the add row operation to make each zero
                for i in range(row + 1, len(self.matrix)):
                    if self.matrix[i][self.firstNonZero(self.matrix[row])] != 0:
                        self.addElements(-self.matrix[i][self.firstNonZero(self.matrix[i])] / self.matrix[row][self.firstNonZero(self.matrix[row])], row, i)
            # Go to the next pivot and repeat
            self.findREF(row + 1)
        self.outputThings()

    # Finds and outputs the RREF of the matrix
    def findRREF(self, row):
        # On the first iteration only, put the matrix in REF before doing anything else
        if row == 0:
            self.findREF(0)
        if row < len(self.matrix):
            # Check to make sure the row is not all zero
            if self.firstNonZero(self.matrix[row]) != sys.maxsize:
                # If the pivot is not 1, make it 1 by multiplying by itself^(-1)
                if self.matrix[row][self.firstNonZero(self.matrix[row])] != 1:
                    self.multElements(1/self.matrix[row][self.firstNonZero(self.matrix[row])], row)
                # Iterate through every element above the pivot in its column (ones below are already zero from REF), and make each zero
                for i in range(0, row):
                    if self.matrix[i][self.firstNonZero(self.matrix[row])] != 0:
                        self.addElements(-self.matrix[i][self.firstNonZero(self.matrix[row])], row, i)
            # Go to the next pivot and repeat
            self.findRREF(row + 1)
        self.outputThings

        
    # Turns the matrix into both outputs and sets both outputs
    def outputThings(self):
        self.scanForLongest()
        self.outputAsMatrix.setText(self.matrixFromList(self.matrix))
        self.outputAsLaTeX.setText(self.LaTeXFromList(self.matrix))

    # Sets longest to the length of the longest output string in the matrix output, which is used for spacing to align columns of the matrix
    def scanForLongest(self):
        self.longest = 0
        for i in range(len(self.matrix)):
            for j in range(len(self.matrix[i])):
                if type(self.matrix[i][j]) is int:
                    if self.longest < len(f"{self.matrix[i][j]}"):
                        self.longest = len(f"{self.matrix[i][j]}")
                elif type(self.matrix[i][j]) is Fraction:
                    ratio = j.as_integer_ratio()
                    if self.longest < len(f"{ratio[0]}/{ratio[1]}"):
                        self.longest = len(f"{ratio[0]}/{ratio[1]}")

# This is here so that the program actually opens
if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    # Define the UI
    widget = Interface()
    widget.resize(820,710)
    # Show the UI
    widget.show()

    sys.exit(app.exec())