class LibraryBookADT:
    """
    Pseudocode for compute_refined_metric():
    1. Check whether the data list is empty.
    2. If it is empty, return zero values.
    3. Compute the total and average of the stored records.
    4. Find the maximum stored record.
    5. Return the average and maximum in a dictionary.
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
            print("Overflow: record cannot be inserted because capacity is full.")

    def compute_refined_metric(self):
        if not self._data:
            return {
                "refined_average": 0,
                "maximum": 0
            }

        return {
            "refined_average": sum(self._data) / len(self._data),
            "maximum": max(self._data)
        }

    def display_all(self):
        checksum = sum(self._data) % 97

        print("Full Name: DADMER MOI MARMETO")
        print("Student ID:", self.student_id)
        print("Checksum:", checksum)
        print("Stored Elements:", self._data)