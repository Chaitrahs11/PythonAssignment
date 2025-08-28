def validate_marks(marks_str):
    try:
        marks = float(marks_str)
        if 0 <= marks <= 100:
            return marks
        else:
            print("Marks must be between 0 and 100.")
            return None
    except ValueError:
        print("Invalid marks input.")
        return None
