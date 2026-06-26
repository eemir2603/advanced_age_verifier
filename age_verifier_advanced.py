import datetime
import logging

# Configure logging to keep proper system logs (preferred over print)
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

class AgeVerifier:
    """A system class that securely verifies a user's age."""

    def __init__(self, required_age: int = 18):
        # Set the default age limit to 18, which can be modified if needed.
        self.required_age = required_age

    def calculate_age(self, birth_date: datetime.date) -> int:
        """Calculates the exact age from the birth date (accounts for leap years and months)."""
        today = datetime.date.today()
        # Subtract 1 from the age if the birthday hasn't occurred yet this year (True=1, False=0)
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
        return age

    def verify(self, date_string: str) -> bool:
        """Processes the date string input and verifies the age."""
        try:
            # Convert user input to a datetime object (Format: Day-Month-Year)
            birth_date = datetime.datetime.strptime(date_string, "%d-%m-%Y").date()

            # Block if a future date or today's date is entered
            if birth_date >= datetime.date.today():
                raise ValueError("Birth date cannot be today or in the future!")

            # Calculate the age
            age = self.calculate_age(birth_date)

            # Check against the age limit
            if age >= self.required_age:
                logging.info(f"Verification Successful! Your age: {age}. You may proceed.")
                return True
            else:
                logging.warning(f"Verification Failed! Your age ({age}) is below the required minimum age ({self.required_age}).")
                return False

        except ValueError as e:
            # Invalid date format (e.g., 32nd day) or manually raised ValueErrors
            logging.error(f"Invalid input: {e}. Please enter a valid date in DD-MM-YYYY format.")
            return False
        except Exception as e:
            # For any other unexpected errors
            logging.critical(f"An unexpected error occurred in the system: {e}")
            return False

# --- System Usage and Testing ---
if __name__ == "__main__":
    # Create a verifier object with an age limit of 18
    verifier = AgeVerifier(required_age=18)

    print("--- Welcome to the Advanced Age Verification System ---")
    
    # Get input from the user
    user_input = input("Please enter your birth date (e.g., 25-10-2005): ")

    # Run the verification
    is_valid = verifier.verify(user_input)
    
    if is_valid:
        print("\nLogging into the system...")
    else:
        print("\nSystem access denied.")