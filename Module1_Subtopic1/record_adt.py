class LibraryBookADT:
    """
    Pseudocode:
    1. Store the student ID and capacity.
    2. Start with an empty list.
    3. Add records while the list is not full.
    4. Calculate the average and highest value.
    5. Display the student ID and records.
    """

    def __init__(self, student_id, capacity):
        self._data = []
        self._capacity = capacity
        self.student_id = student_id

    def initialize(self):
        self._data = []

    def insert_record(self, value):
        if len(self._data) < self._capacity:
            self._data.append(value)
        else:
            print("The list is full.")

    def compute_refined_metric(self):
        average = sum(self._data) / len(self._data)
        highest = max(self._data)

        return {
            "average": average,
            "maximum": highest
        }

    def display_all(self):
        print("Student ID:", self.student_id)
        print("Records:", self._data)