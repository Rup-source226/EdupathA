import sqlite3

def populate_database():
    db_file = 'colleges.db'
    
    # Use a context manager to ensure the connection is closed properly
    try:
        with sqlite3.connect(db_file) as conn:
            cursor = conn.cursor()

            # Drop table if exists to recreate with new schema
            cursor.execute('DROP TABLE IF EXISTS colleges')

            # Create table
            cursor.execute('''
            CREATE TABLE colleges (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                major TEXT,
                category TEXT,
                city TEXT,
                state TEXT,
                tuition INTEGER,
                website TEXT
            )
            ''')
            
            # Optional: Clear existing data to avoid duplicates on re-run
            cursor.execute('DELETE FROM colleges')

            # List of Indian Engineering Colleges
            # Tuition is approximate annual fees in INR
            delhicolleges_data = [
        # --- Engineering ---
        ("Indian Institute of Technology (IIT) Delhi", "Engineering", "Government", "Hauz Khas", "Delhi", 120000, "https://www.iitd.ac.in/"),
        ("Delhi Technological University (DTU)", "Engineering", "Government", "Rohini", "Delhi", 110000, "https://www.dtu.ac.in/"),
        ("Netaji Subhas University of Technology (NSUT)", "Engineering", "Government", "Dwarka", "Delhi", 105000, "https://www.nsut.ac.in/"),
        ("Indraprastha Institute of Information Technology (IIIT) Delhi", "Engineering", "Government", "Okhla", "Delhi", 200000, "https://www.iiitd.ac.in/"),
        ("Jamia Millia Islamia", "Engineering", "Government", "Jamia Nagar", "Delhi", 16000, "https://www.jmi.ac.in/"),
        ("Maharaja Agrasen Institute of Technology (MAIT)", "Engineering", "Private", "Rohini", "Delhi", 70000, "https://www.mait.ac.in/"),
        ("Bharati Vidyapeeth's College of Engineering (BVCOE)", "Engineering", "Private", "Paschim Vihar", "Delhi", 75000, "https://www.bvcoend.ac.in/"),
        ("Guru Tegh Bahadur Institute of Technology (GTBIT)", "Engineering", "Private", "Rajouri Garden", "Delhi", 65000, "https://www.gtbit.org/"),

        # --- Law ---
        ("National Law University (NLU) Delhi", "Law", "Government", "Dwarka", "Delhi", 90000, "https://www.nludelhi.ac.in/"),
        ("Faculty of Law, University of Delhi", "Law", "Government", "North Campus", "Delhi", 5000, "https://www.du.ac.in/"),
        ("University School of Law and Legal Studies (GGSIPU)", "Law", "Government", "Dwarka", "Delhi", 40000, "https://www.ipu.ac.in/"),
        ("Amity Law School", "Law", "Private", "Noida/Delhi NCR", "Delhi", 130000, "https://www.amity.edu/als/"),
        ("Vivekananda Institute of Professional Studies (VIPS)", "Law", "Private", "Pitampura", "Delhi", 55000, "https://www.vips.edu/"),
        ("Fairfield Institute of Management and Technology", "Law", "Private", "Kapashera", "Delhi", 50000, "https://www.fimt-ggsipu.ac.in/"),

        # --- Management ---
        ("Faculty of Management Studies (FMS)", "Management", "Government", "North Campus", "Delhi", 50000, "https://www.fms.edu/"),
        ("Department of Management Studies (DMS) IIT Delhi", "Management", "Government", "Hauz Khas", "Delhi", 300000, "https://www.dms.iitd.ac.in/"),
        ("Delhi School of Economics (DSE)", "Management", "Government", "North Campus", "Delhi", 15000, "https://www.econdse.org/"),
        ("FORE School of Management", "Management", "Private", "Qutab Institutional Area", "Delhi", 400000, "https://www.fsm.ac.in/"),
        ("Lal Bahadur Shastri Institute of Management (LBSIM)", "Management", "Private", "Dwarka", "Delhi", 275000, "https://www.lbsim.ac.in/"),
        ("Jagan Institute of Management Studies (JIMS)", "Management", "Private", "Rohini", "Delhi", 215000, "https://www.jimsindia.org/"),

        # --- Medical ---
        ("All India Institute of Medical Sciences (AIIMS)", "Medical", "Government", "Ansari Nagar", "Delhi", 1500, "https://www.aiims.edu/"),
        ("Maulana Azad Medical College (MAMC)", "Medical", "Government", "Bahadur Shah Zafar Marg", "Delhi", 2500, "https://www.mamc.ac.in/"),
        ("Vardhman Mahavir Medical College (VMMC)", "Medical", "Government", "Safdarjung", "Delhi", 18000, "https://www.vmmc-sjh.nic.in/"),
        ("Lady Hardinge Medical College (LHMC)", "Medical", "Government", "Connaught Place", "Delhi", 2000, "https://www.lhmc-hosp.gov.in/"),
        ("Hamdard Institute of Medical Sciences (HIMSR)", "Medical", "Private", "Hamdard Nagar", "Delhi", 700000, "https://www.himsr.co.in/"),
        ("Army College of Medical Sciences (ACMS)", "Medical", "Private", "Delhi Cantt", "Delhi", 180000, "https://www.acms.ac.in/"),

        # --- Nursing ---
        ("Rajkumari Amrit Kaur College of Nursing", "Nursing", "Government", "Lajpat Nagar", "Delhi", 4000, "https://www.rakcon.com/"),
        ("Ahilya Bai College of Nursing", "Nursing", "Government", "Lok Nayak Hospital", "Delhi", 3500, "https://www.lnhdelhi.org/"),
        ("AIIMS College of Nursing", "Nursing", "Government", "Ansari Nagar", "Delhi", 1000, "https://www.aiims.edu/"),
        ("Holy Family College of Nursing", "Nursing", "Private", "Okhla", "Delhi", 45000, "https://www.hfcnursing.com/"),
        ("St. Stephen's Hospital College of Nursing", "Nursing", "Private", "Tis Hazari", "Delhi", 40000, "https://www.ststephenshospital.org/"),
        ("Salokaya College of Nursing", "Nursing", "Private", "Rithala", "Delhi", 35000, "https://www.salokaya.org/"),

        # --- Pharmacy ---
        ("Delhi Institute of Pharmaceutical Sciences and Research (DIPSAR)", "Pharmacy", "Government", "Pushp Vihar", "Delhi", 15000, "https://www.dipsar.ac.in/"),
        ("Delhi Pharmaceutical Sciences and Research University (DPSRU)", "Pharmacy", "Government", "Pushp Vihar", "Delhi", 20000, "https://www.dpsru.edu.in/"),
        ("Jamia Hamdard (School of Pharm. Education)", "Pharmacy", "Private", "Hamdard Nagar", "Delhi", 65000, "https://www.jamiahamdard.edu/"),
        ("Aditya College of Pharmacy and Science", "Pharmacy", "Private", "Kapashera", "Delhi", 45000, "https://www.adityacollege.in/"),
        ("Subramania Bharati College of Science & Technology", "Pharmacy", "Private", "Holambi Khurd", "Delhi", 40000, "https://www.sbcst.edu.in/")
    ]

            cg_college_data = [
    # --- Engineering ---
    ("IIT Bhilai", "Engineering", "Government", "Bhilai", "Chhattisgarh", 100000, "https://www.iitbhilai.ac.in/"),
    ("NIT Raipur", "Engineering", "Government", "Raipur", "Chhattisgarh", 62500, "https://www.nitrr.ac.in/"),
    ("IIIT Naya Raipur", "Engineering", "Government", "Naya Raipur", "Chhattisgarh", 90000, "https://www.iiitnr.ac.in/"),
    ("Government Engineering College (GEC)", "Engineering", "Government", "Raipur", "Chhattisgarh", 15000, "https://www.gecraipur.ac.in/"),
    ("Government Engineering College (GEC)", "Engineering", "Government", "Bilaspur", "Chhattisgarh", 15000, "https://www.gecbilaspur.ac.in/"),
    ("Government Engineering College (GEC)", "Engineering", "Government", "Jagdalpur", "Chhattisgarh", 15000, "https://www.gecjd.ac.in/"),
    ("Bhilai Institute of Technology (BIT)", "Engineering", "Private", "Durg", "Chhattisgarh", 45000, "https://www.bitraipur.ac.in/"),
    ("Shri Shankaracharya Technical Campus", "Engineering", "Private", "Bhilai", "Chhattisgarh", 42000, "https://www.sstc.ac.in/"),
    ("Rungta College of Engineering & Technology", "Engineering", "Private", "Bhilai", "Chhattisgarh", 40000, "https://www.rungta.ac.in/"),
    ("OP Jindal University", "Engineering", "Private", "Raigarh", "Chhattisgarh", 55000, "https://www.opju.ac.in/"),

    # --- Medical ---
    ("AIIMS Raipur", "Medical", "Government", "Raipur", "Chhattisgarh", 1500, "https://www.aiimsraipur.edu.in/"),  # Highly subsidized
    ("Pt. J.N.M. Medical College", "Medical", "Government", "Raipur", "Chhattisgarh", 25000, "https://www.ptjnmcraipur.ac.in/"),
    ("CIMS Bilaspur", "Medical", "Government", "Bilaspur", "Chhattisgarh", 25000, "https://www.cimsbilaspur.ac.in/"),
    ("Late Shri Baliram Kashyap Memorial Medical College", "Medical", "Government", "Jagdalpur", "Chhattisgarh", 25000, "https://www.lsbkmc.ac.in/"),
    ("Late Shri Lakhi Ram Agrawal Memorial Medical College", "Medical", "Government", "Raigarh", "Chhattisgarh", 25000, "https://www.lslramc.ac.in/"),
    ("Shri Shankaracharya Institute of Medical Science", "Medical", "Private", "Bhilai", "Chhattisgarh", 350000, "https://www.ssims.ac.in/"),
    ("Raipur Institute of Medical Sciences (RIMS)", "Medical", "Private", "Raipur", "Chhattisgarh", 325000, "https://www.rims.ac.in/"),
    ("Chandulal Chandrakar Memorial Medical College", "Medical", "Government", "Durg", "Chhattisgarh", 25000, "https://www.ccmmc.ac.in/"),

    # --- Management ---
    ("IIM Raipur", "Management", "Government", "Raipur", "Chhattisgarh", 400000, "https://www.iimraipur.ac.in/"),
    ("Amity University", "Management", "Private", "Raipur", "Chhattisgarh", 120000, "https://www.amity.edu/raipur/"),
    ("ITM University", "Management", "Private", "Raipur", "Chhattisgarh", 85000, "https://www.itmuniversity.ac.in/"),
    ("MATS University", "Management", "Private", "Raipur", "Chhattisgarh", 60000, "https://www.matsuniversity.ac.in/"),
    ("Shri Shankaracharya Institute of Professional Management", "Management", "Private", "Raipur", "Chhattisgarh", 45000, "https://www.ssipmt.com/"),
    ("Bhilai Institute of Technology (MBA Dept)", "Management", "Private", "Durg", "Chhattisgarh", 40000, "https://www.bitraipur.ac.in/"),

    # --- Law ---
    ("Hidayatullah National Law University (HNLU)", "Law", "Government", "Raipur", "Chhattisgarh", 110000, "https://www.hnlu.ac.in/"),
    ("Govt. J. Yoganandam Chhattisgarh College", "Law", "Government", "Raipur", "Chhattisgarh", 5000, "https://www.jycc.ac.in/"),
    ("School of Law, Guru Ghasidas Vishwavidyalaya", "Law", "Government", "Bilaspur", "Chhattisgarh", 7000, "https://www.ggu.ac.in/"),
    ("Kalinga University (Faculty of Law)", "Law", "Private", "Raipur", "Chhattisgarh", 40000, "https://www.kalingauniversity.ac.in/"),
    ("Amity Law School", "Law", "Private", "Raipur", "Chhattisgarh", 90000, "https://www.amity.edu/als-raipur/"),
    ("MATS Law School", "Law", "Private", "Raipur", "Chhattisgarh", 55000, "https://www.matslaw.ac.in/"),

    # --- Nursing ---
    ("Government College of Nursing", "Nursing", "Government", "Raipur", "Chhattisgarh", 4000, "https://www.gcnraipur.ac.in/"),
    ("College of Nursing, AIIMS Raipur", "Nursing", "Government", "Raipur", "Chhattisgarh", 1000, "https://www.aiimsraipur.edu.in/"),
    ("Government Nursing College", "Nursing", "Government", "Bilaspur", "Chhattisgarh", 4000, "https://www.gncbilaspur.ac.in/"),
    ("Apollo College of Nursing", "Nursing", "Private", "Durg", "Chhattisgarh", 35000, "https://www.apollocn.ac.in/"),
    ("Shri Shankaracharya College of Nursing", "Nursing", "Private", "Bhilai", "Chhattisgarh", 32000, "https://www.sscnbhilai.ac.in/"),
    ("Columbia College of Nursing", "Nursing", "Private", "Raipur", "Chhattisgarh", 30000, "https://www.columbiacn.ac.in/"),

    # --- Pharmacy ---
    ("SLT Institute of Pharmaceutical Sciences (GGU)", "Pharmacy", "Government", "Bilaspur", "Chhattisgarh", 15000, "https://www.ggu.ac.in/"),
    ("Government Girls Polytechnic (Pharmacy Dept)", "Pharmacy", "Government", "Raipur", "Chhattisgarh", 3000, "https://www.ggpolycg.ac.in/"),
    ("Columbia Institute of Pharmacy", "Pharmacy", "Private", "Raipur", "Chhattisgarh", 35000, "https://www.cipraipur.ac.in/"),
    ("Rungta College of Pharmaceutical Sciences", "Pharmacy", "Private", "Bhilai", "Chhattisgarh", 38000, "https://www.rungta.ac.in/"),
    ("Apollo College of Pharmacy", "Pharmacy", "Private", "Durg", "Chhattisgarh", 36000, "https://www.apollocp.ac.in/"),
    ("Shri Rawatpura Sarkar Institute of Pharmacy", "Pharmacy", "Private", "Kumhari", "Chhattisgarh", 34000, "https://www.srsip.ac.in/"),
]
            # Merge lists
            all_colleges = delhicolleges_data + cg_college_data

            # Bulk Insert
            cursor.executemany('''
                INSERT INTO colleges (name, major, category, city, state, tuition, website)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', all_colleges)

            conn.commit()
            print(f"Database successfully populated with {len(all_colleges)} records.")

    except sqlite3.Error as e:
        print(f"An error occurred: {e}")

if __name__ == '__main__':
    populate_database()