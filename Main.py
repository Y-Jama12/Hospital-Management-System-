# Imports
from Admin import Admin
from Doctor import Doctor
from Patient import Patient

def main():
    """
    the main function to be ran when the program runs
    """

    # Initialising the actors
    admin = Admin('admin','123','B1 1AB') # username is 'admin', password is '123'
    doctors = [Doctor('John','Smith','Internal Med.'), Doctor('Jone','Smith','Pediatrics'), Doctor('Jone','Carlos','Cardiology')]
    patients = [Patient('Sara','Smith', 20, '07012345678','B1 234','Fatigue'), Patient('Mike','Jones', 37,'07555551234','L2 2AB','Nausea'), Patient('Daivd','Smith', 15, '07123456789','C1 ABC','Fever')]
    discharged_patients = []

    # keep trying to login tell the login details are correct
    while True:
        if admin.login():
            running = True # allow the program to run

            
            break
        else:
            print('Incorrect username or password.')

    while running:
        # print the menu
        print('Choose the operation:')
        print(' 1- Register/view/update/delete doctor')
        print(' 2- View or Add patients')
        print(' 3- Discharge a patient')
        print(' 4- View Discharged patient')
        print(' 5- Assign doctor to a patient')
        print(' 6- Update admin detais')
        print(' 7- View Admin Details')
        print(' 8- Report')
        print(' 9- Book Appointment ')
        print(' 10- Quit')
        # Store data in a text file


        # get the option
        op = input('Option: ')

        if op == '1':
            # 1- Register/view/update/delete doctor
            admin.doctor_management(doctors)
            
        
        elif op == '2':
            admin.view_patient(patients)
            while True:
             op = input('Do you want to add a patient(Y/N):').lower()
             if op == 'yes' or op == 'y':
                admin.add_patient_to_list(patients) 
                
            

             elif op == 'no' or op == 'n':
                break

            
            else:
                print('Please answer by yes or no.')
            
        elif op == '3':
            # 2- View or discharge patients
            admin.view_patient(patients)
         

            while True:
                op = input('Do you want to discharge a patient(Y/N):').lower()

                if op == 'yes' or op == 'y':
                    admin.discharge(patients,discharged_patients)
                    
                    
                   

                elif op == 'no' or op == 'n':
                    break

                # unexpected entry
                else:
                    print('Please answer by yes or no.')
        
        elif op == '4':
            # 3 - view discharged patients
            admin.view_discharge(discharged_patients)
          

        elif op == '5':
            # 4- Assign doctor to a patient
            admin.assign_doctor_to_patient(patients, doctors)

        elif op == '6':
            # 5- Update admin detais
            admin.update_details()
        elif op == '7':
            view = admin.view_admin()
            print(f'Username: {view["username"]}')
            print(f'Password: {view["password"]}')
            print(f'Address: {view["address"]}')
            
        elif op == '8':
                admin.management_report(patients,doctors)
            
           
        elif op == '9':
            admin.assign_appointment(doctors,patients)
            
        elif op == '10':
              break

        else:
            # the user did not enter an option that exists in the menu
            print('Invalid option. Try again')



   

if __name__ == '__main__':
    main()
