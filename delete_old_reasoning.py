
from database import get_db_connection

connection = get_db_connection()

connection.execute(
    "DELETE FROM questions WHERE subject = ?",
    ("Reasoning",)
)

connection.commit()
connection.close()

print("Old Reasoning questions removed successfully!")
