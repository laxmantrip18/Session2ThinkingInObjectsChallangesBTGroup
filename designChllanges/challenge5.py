
class Patient:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"{self.name} (Age: {self.age})"

class Ward:
    def __init__(self, ward_name):
        self.ward_name = ward_name
        self.patients = []

    def admit_patient(self, patient):
        self.patients.append(patient)

    def get_patients(self):
        return self.patients


class Surgeon:
    def __init__(self, name):
        self.name = name
        self.my_patients = []

    def assign_patient(self, patient):
        self.my_patients.append(patient)

    def get_operated_patients(self):
        return self.my_patients

class SeniorSurgeon(Surgeon):
    def __init__(self, name):
        super().__init__(name)
        self.type = "Senior"

class Hospital:
    def __init__(self, name):
        self.name = name
        self.wards = []
        self.surgeons = []

    def add_ward(self, ward):
        self.wards.append(ward)

    def add_surgeon(self, surgeon):
        self.surgeons.append(surgeon)

    def get_total_patient_count(self):
        total = 0
        for ward in self.wards:
            total += len(ward.get_patients())
        return total

h1 = Hospital("City General")
ward_icu = Ward("ICU")
ward_gen = Ward("General Ward")

# Add Wards to Hospital
h1.add_ward(ward_icu)
h1.add_ward(ward_gen)

# Create Doctors
dr_strange = SeniorSurgeon("Dr. Strange")
dr_house = Surgeon("Dr. House")

# Create Patients
p1 = Patient("John Doe", 30)
p2 = Patient("Jane Smith", 25)
p3 = Patient("Bob Brown", 50)

# Workflow: Admit Patients to Wards
ward_icu.admit_patient(p1)   
ward_gen.admit_patient(p2)    
ward_gen.admit_patient(p3)     

# Workflow: Assign Surgeons to Patients
dr_strange.assign_patient(p1)  
dr_house.assign_patient(p2)    
dr_house.assign_patient(p3)   

print(f"Total Patients: {h1.get_total_patient_count()}")

print(f"Patients operated by {dr_house.name}: {dr_house.get_operated_patients()}")

print(f"Patients in {ward_gen.ward_name}: {ward_gen.get_patients()}")
