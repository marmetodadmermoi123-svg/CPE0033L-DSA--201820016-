from record_adt import LibraryBookADT

student_id = "201820016"
capacity = 6

adt = LibraryBookADT(student_id, capacity)

adt.insert_record(7)
adt.insert_record(10)
adt.insert_record(13)
adt.insert_record(16)
adt.insert_record(19)
adt.insert_record(22)

adt.display_all()

result = adt.compute_refined_metric()
print("Result:", result)