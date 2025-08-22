from Doctor import Doctor
from Patient import Patient


class Admin:
    """A class that deals with the Admin operations"""
    def __init__(self, username, password, address = ''):
        """
        Args:
            username (string): Username
            password (string): Password
            address (string, optional): Address Defaults to ''
        """

        self.__username = username
        self.__password = password
        self.__address =  address

    def view(self,a_list):
        """
        print a list
        Args:
            a_list (list): a list of printables
        """
        for index, item in enumerate(a_list):
            print(f'{index+1:3}|{item}')

    def login(self) :
        """
        A method that deals with the login
        Raises:
            Exception: returned when the username and the password ...
                    ... don`t match the data registered
        Returns:
            string: the username
        """
    
        print("-----Login-----")
        #Get the details of the admin

        username = input('Enter the username: ')
        password = input('Enter the password: ')

        # check if the username and password match the registered ones
        return self.__username in username and self.__password == password





    def find_index(self,index,doctors):
        
            # check that the doctor id exists          
        if index in range(0,len(doctors)):
            
            return index

        # if the id is not in the list of doctors
        else:
            return False
            
    def get_doctor_details(self) :
        """
        Get the details needed to add a doctor
        Returns:
            first name, surname and ...
                            ... the speciality of the doctor in that order.
        """
        first_name = input('Enter the first name: ')
        surname = input('Enter the surname: ')
        speciality = input('Enter the speciality: ')
        return first_name, surname, speciality

    def doctor_management(self, doctors):
        """
        A method that deals with registering, viewing, updating, deleting doctors
        Args:
            doctors (list<Doctor>): the list of all the doctors names
        """

        print("-----Doctor Management-----")

        # menu
        print('Choose the operation:')
        print(' 1 - Register')
        print(' 2 - View')
        print(' 3 - Update')
        print(' 4 - Delete') 

        op = input('Input: ')


        # register
        if op == '1':
            print("-----Register-----")

            # get the doctor details
            print('Enter the doctor\'s details:')
            first_name, surname, speciality = self.get_doctor_details()

            # check if the name is already registered
           
            for doctor in doctors:
                if first_name == doctor.get_first_name() and surname == doctor.get_surname():
                    print('Name already exists.')
                    
            else:
                    new_doctor = Doctor(first_name, surname, speciality)
                    doctors.append(new_doctor)
                    print('Doctor registered.')
                                             
            
        # View
        elif op == '2':
            print("-----List of Doctors-----")
            self.view(doctors)
            

        # Update
        elif op == '3':
            while True:
                print("-----Update Doctor`s Details-----")
                print('ID |          Full name           |  Speciality')
                self.view(doctors)
                try:
                    index = int(input('Enter the ID of the doctor: ')) - 1
                    
                    doctor_index=self.find_index(index,doctors)
                    
                    if doctor_index!=False:
                        doctor = doctors[doctor_index]
                
                        break
                        
                    else:
                        print("Doctor not found")

                    
                        # doctor_index is the ID mines one (-1)
                        

                except ValueError: # the entered id could not be changed into an int
                    print('The ID entered is incorrect')
        
        

            
            print('Choose the field to be updated:')
            print(' 1 First name')
            print(' 2 Surname')
            print(' 3 Speciality')
            op = (input('Input: ')) # make the user input lowercase
          
            
            if op == '1':
                
                new_first_name = input('Enter the new first name: ')
                doctor.set_first_name(new_first_name)


               
               
                   
            elif op == '2':
                
                new_surname = input('Enter the new  surname: ')
                doctor.set_surname(new_surname)
                
            elif op == '3':
                new_speciality = input('Enter the new  speciality: ')
                doctor.set_speciality(new_speciality)

          

        # Delete
        elif op == '4':
            while True:
             print("-----Delete Doctor-----")
             print('ID |          Full Name           |  Speciality')
             self.view(doctors)
            
        
             doctor_index = int(input('Enter the ID of the doctor: ')) - 1
             if doctor_index in range(0, len(doctors)):
               
                del doctors[doctor_index]
                print('Doctor deleted.')
                break
        
             else:
                print('Invalid input. Please enter a valid ID.')
                break


            

    def view_patient(self, patients):
        """
        print a list of patients
        Args:
            patients (list<Patients>): list of all the active patients
        """
        print("-----View Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode | Symptoms ')
   
        self.view(patients)
        

    def assign_doctor_to_patient(self, patients, doctors):
        """
        Allow the admin to assign a doctor to a patient
        Args:
            patients (list<Patients>): the list of all the active patients
            doctors (list<Doctor>): the list of all the doctors
        """
        print("-----Assign-----")

        print("-----Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode | Symptoms ')
        self.view(patients)

        patient_index = input('Please enter the patient ID: ')

        try:
            # patient_index is the patient ID mines one (-1)
            patient_index = int(patient_index) -1

            # check if the id is not in the list of patients
            if patient_index not in range(len(patients)):
                print('The id entered was not found.')
                return # stop the procedures

        except ValueError: # the entered id could not be changed into an int
            print('The id entered is incorrect')
            return # stop the procedures

        print("-----Doctors Select-----")
        print('Select the doctor that fits these symptoms:')
        

        print('--------------------------------------------------')
        print('ID |          Full Name           |  Speciality   ')
        self.view(doctors)
        doctor_index = input('Please enter the doctor ID: ')

        try:
            # doctor_index is the patient ID mines one (-1)
            doctor_index = int(doctor_index) -1

            # check if the id is in the list of doctors
            if self.find_index(doctor_index,doctors)!=False:
                patient = patients[patient_index]
                doctor = doctors[doctor_index]
                patient.link(doctor.full_name())
                print('The patient is now assign to the doctor.')
                self.view_patient(patients)

            else:
                print('The id entered was not found.')

        except ValueError: # the entered id could not be changed into an in
            print('The id entered is incorrect')


    def discharge(self, patients, discharged_patients):
        """
        Allow the admin to discharge a patient when treatment is done
        Args:
            patients (list<Patients>): the list of all the active patients
            discharge_patients (list<Patients>): the list of all the non-active patients
        """
        print("-----Discharge Patient-----")

        patient_index = int(input('Enter the ID of the Patient: ')) - 1
        if patient_index in range(0, len(patients)):
           discharged_patient = patients.pop(patient_index)
       
           discharged_patients.append(discharged_patient)
           print('Patient has been discharged.')
   
        else:
           print('Invalid input. Please enter a valid ID.')

    

    def view_discharge(self, discharged_patients):
        """
        Prints the list of all discharged patients
        Args:
            discharge_patients (list<Patients>): the list of all the non-active patients
        """

        print("-----Discharged Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode | Symptoms ')
       
        self.view(discharged_patients)
    def view_admin(self):
        return {'username': self.__username, 'password': self.__password, 'address': self.__address}
         
        
        
    
    def update_details(self):
        """
        Allows the user to update and change username, password and address
        """
        while True:
         print('Choose the field to be updated:')
         print(' 1 Username')
         print(' 2 Password')
         print(' 3 Address')
         op = int(input('Input: '))
        
        

         if op == 1:
            username = input('Enter the new username: ')
            self.__username = username
            
            
        
           

         elif op == 2:
            password = input('Enter the new password: ')
            self.__password = password
            
                

         elif op == 3:
            address = input('Enter New address: ')
            self.__address =  address
         
         else:
             print('Invalid input. Please enter a valid option.')
         exit = input('Do you want to make another change? (Y/N):')
         if exit.lower() == 'n':
             break
        

    def management_report(self, patients, doctors):
     patients_doctor = {}
     for doctor in doctors:
        patients_doctor[doctor.full_name()] = 0

     for patient in patients:
        doctor_name = patient.get_doctor()
        if doctor_name in patients_doctor:
            patients_doctor[doctor_name] += 1

     print(f'Total number of doctors: {len(doctors)}')
     for doctor, patient_count in patients_doctor.items():
        print(f'{doctor}: {patient_count} patients')


    
    def add_patient_to_list(self, patients):

     first_name = input("Enter patient first name: ")
     surname = input("Enter patient surname: ")
     age = input("Enter patient age: ")
     mobile = input("Enter patient mobile: ")
     postcode = input("Enter patient postcode: ")
     symptoms = input("Enter patient symptoms: ")


     new_patient = Patient(first_name, surname, age, mobile, postcode,symptoms)

 
     patients.append(new_patient)

     print("Patient added to the list.")
     self.view_patient(patients)
     
    def assign_appointment(self,doctors,patients):
         self.view(doctors)
         try:
          doctor_index = int(input('Please enter the doctor ID: '))-1
          if doctor_index!=False:
            month = input('Please enter the month of the appointment: ')
            doctors[doctor_index].book_appointment(month)
            print("Appointment has been booked")
          else:
            print('The id entered was not found.')
         except ValueError:
             print("please enter a valid ID")








    
   

        
        
        



        


        

