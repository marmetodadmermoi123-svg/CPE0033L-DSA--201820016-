from record_adt import LibraryBookADT

student_id = "201820016"
capacity = 6

readings = [7, 10, 13, 16, 19, 22]

adt = LibraryBookADT(student_id, capacity)

for reading in readings:
    adt.insert_record(reading)

adt.insert_record(25)

adt.display_all()

metrics = adt.compute_refined_metric()
print("Refined Metrics:", metrics)
