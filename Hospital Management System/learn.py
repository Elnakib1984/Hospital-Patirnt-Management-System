

patients = []

while True:
    patient_name = input("Enter Patient's name: ")
    patient_number = input("Enter Patient's number: ")
    patient_age = input("Enter Patient's age: ")
    patient_gender = input("Enter Patient's gender: ")
    patient_disease = input("Enter Patient's disease: ")
    patient_doctor = input("Enter Patient's doctor: ")

    
    patient = {
        "name": patient_name,
        "number": patient_number,
        "age": patient_age,
        "gender": patient_gender,
        "disease": patient_disease,
        "doctor": patient_doctor
    }

    
    patients.append(patient)


    more = input("Add another patient? (yes/no): ")
    if more.lower() != "yes":
        break


print(patients)