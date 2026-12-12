# Lessons Learned:

Before writing the actual code, I made a flowchart detailing the steps and methods that the program would need to have.  This helped me get a better idea of what the user would see and how that would be implemented on the developer end, and also helped build planning skills.

The project was made in a venv virtual environment, which was my first time setting up and using one.  While setting up for the project, I learned how to use venv from their documentation.

The GUI library that I used was PyQT, in the form of PySide6.  I used the documentation to learn the syntax of PySide6 and the way it is set up, as well as how to use the specific widgets (QTextEdit, QLineEdit, QLabel, QPushButton) that I needed for the project.

I also used the Fraction package to handle non-Integer values in matrices.  I had not used this package before, and learned how to from its documentation.

# Opportunities:

There are several parts of the program that could be improved:

Some methods, especially the method to display output as a matrix, have a high time complexity that could likely be reduced to make the program more efficient with very large matrices.

The program, despite handling fraction outputs, does not handle fractions in the input box, and that functionality could be added.

The program could also be expanded to be able to compute row operations with matrices containing variables instead of just real numbers, though that would require rewriting the input handling method.

# Wins:

One of the biggest wins for me was completing the input and output handling, and first being able to see my program actually function.  In addition to this, dealing with one particular bug where Python wouldn't register a variable as a String despite it being set to the output of a String-returning method was a big win due to the amount of time it took to resolve.

Another significant win was completing the application as a whole, as the last thing that I did was fix a large issue with the REF and RREF functions where they would output incorrect matrices.

I also consider the GUI design to be a win, as it is intuitive and user-friendly, and it is the part of the project which took the most effort to create.  It also has a step-by-step manual mode which can be used to learn how row operations work.
