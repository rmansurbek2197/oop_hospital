class Patient:
    def __init__(self, pid, name, age):
        self.pid = pid
        self.name = name
        self.age = age
        self.diagnosis = None


class Doctor:
    def __init__(self, did, name, specialty):
        self.did = did
        self.name = name
        self.specialty = specialty
        self.patients = []


class Hospital:
    def __init__(self):
        self.patients = {}
        self.doctors = {}

    def add_patient(self, patient):
        self.patients[patient.pid] = patient

    def add_doctor(self, doctor):
        self.doctors[doctor.did] = doctor

    def assign_doctor(self, pid, did):
        if pid in self.patients and did in self.doctors:
            self.doctors[did].patients.append(pid)

    def diagnose(self, pid, text):
        if pid in self.patients:
            self.patients[pid].diagnosis = text
