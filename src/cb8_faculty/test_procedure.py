from db_connection import get_db_connection

from datetime import date

term_code = "202710"
start_date = date(2026, 9, 1)   # Use your actual start date
end_date = date(2027, 1, 15) 
connection = None

try:
    connection = get_db_connection()
    cursor = connection.cursor()

    print("Connected to database successfully")

    # Step 1: Execute the stored procedure dbo.PKCheck
    print("Executing stored procedure dbo.PKCheck...")
    cursor.execute("EXEC dbo.PKCheck")
    print("dbo.PKCheck executed successfully")

    #  Step 2: Execute the stored procedure Basic Info Creation
    print("Executing stored procedure Basic Info Creation...")
    cursor.execute("EXEC dbo.step1_v2_BasicInfoCreation ?, ?, ?",
                    term_code,
                    start_date,
                    end_date)
    print("dbo.step1_v2_BasicInfoCreation executed successfully")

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