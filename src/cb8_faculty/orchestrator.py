from db_connection import get_db_connection

from datetime import date

def run_cb8_faculty_pipeline(
    term_code: str,
    start_date: date,
    end_date: date,
):
    connection = None
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        print("Connected to database successfully")
        
        # Step 1: Execute the stored procedure dbo.PKCheck
        print("Executing stored procedure dbo.PKCheck...")
        cursor.execute("EXEC dbo.PKCheck")
        print("dbo.PKCheck executed successfully")

        #  Step 2: Execute the stored procedure for Basic Info Creation
        print("Executing stored procedure Basic Info Creation...")
        cursor.execute("EXEC dbo.step1_v2_BasicInfoCreation ?, ?, ?",
                        term_code,
                        start_date,
                        end_date)
        print("dbo.step1_v2_BasicInfoCreation executed successfully")

        # Step 3: Execute the storedd procedure for salary 
        print("Executing stored procedure for salary...")
        cursor.execute("EXEC dbo.step2_v2_SalaryCreation ?, ?, ?",
                        term_code,
                        start_date,
                        end_date)       
        print("dbo.step2_v2_SalaryCreation executed successfully")

        # Step 4: Execute the stored procedure for additional salary
        print("Executing stored procedure for additional salary...")
        cursor.execute("EXEC dbo.step3_v2_SalaryCreation_Manual")
        print("dbo.step3_v2_SalaryCreation_Manual executed successfully")

        # Step 5: Execute the stored procedure for data integrity check
        print("Executing stored procedure for data integrity check...")
        cursor.execute("EXEC dbo.IntegrityCheck_2 ?, ?, ?",
                        term_code,
                        start_date,
                        end_date)       
        print("dbo.IntegrityCheck_2 executed successfully")
        
        # Step 6: Execute the stored procedure for clean data import
        print("Executing stored procedure for clean data import...")
        cursor.execute("EXEC dbo.ImportingScripts_2 ?",
                        term_code)
        print("dbo.ImportingScripts_2 executed successfully")

        connection.commit()

    except Exception as e:
        print("Something failed:")
        print(e)

        if connection is not None:
            connection.rollback()

    finally:
        if connection is not None:
            connection.close()
            print("Connection closed")