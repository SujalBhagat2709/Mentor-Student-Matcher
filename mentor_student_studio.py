"""
Mentor–Student Matcher Studio
-----------------------------
Main interface for Mentor–Student Matcher.
"""

from mentor_student_matcher import MentorStudentMatcher


class MentorStudentStudio:

    def __init__(self):

        self.matcher = MentorStudentMatcher()
        self.student = None

    # ----------------------------------
    # Create Student
    # ----------------------------------
    def create_student(self):

        print(
            "\n========== CREATE STUDENT PROFILE ==========\n"
        )

        student_id = input(
            "Student ID: "
        ).strip()

        name = input(
            "Student Name: "
        ).strip()

        goals = [

            item.strip()

            for item in input(
                "Goals (comma separated): "
            ).split(",")

            if item.strip()

        ]

        skills = [

            item.strip()

            for item in input(
                "Skills (comma separated): "
            ).split(",")

            if item.strip()

        ]

        interests = [

            item.strip()

            for item in input(
                "Interests (comma separated): "
            ).split(",")

            if item.strip()

        ]

        availability = [

            item.strip()

            for item in input(
                "Availability (comma separated): "
            ).split(",")

            if item.strip()

        ]

        self.student = self.matcher.add_student(

            student_id,
            name,
            goals,
            skills,
            interests,
            availability

        )

        print(
            "\nStudent profile created successfully."
        )

    # ----------------------------------
    # Add Mentor
    # ----------------------------------
    def add_mentor(self):

        print(
            "\n========== ADD MENTOR ==========\n"
        )

        mentor_id = input(
            "Mentor ID: "
        ).strip()

        name = input(
            "Mentor Name: "
        ).strip()

        expertise = [

            item.strip()

            for item in input(
                "Expertise (comma separated): "
            ).split(",")

            if item.strip()

        ]

        skills = [

            item.strip()

            for item in input(
                "Skills (comma separated): "
            ).split(",")

            if item.strip()

        ]

        interests = [

            item.strip()

            for item in input(
                "Interests (comma separated): "
            ).split(",")

            if item.strip()

        ]

        availability = [

            item.strip()

            for item in input(
                "Availability (comma separated): "
            ).split(",")

            if item.strip()

        ]

        experience = int(
            input(
                "Experience (years): "
            )
        )

        mentor = self.matcher.add_mentor(

            mentor_id,
            name,
            expertise,
            skills,
            interests,
            availability,
            experience

        )

        print(
            "\nMentor added successfully."
        )

        print(
            f"Mentor ID: {mentor['ID']}"
        )

    # ----------------------------------
    # Find Matches
    # ----------------------------------
    def find_matches(self):

        if not self.student:

            print(
                "\nPlease create a student profile first."
            )

            return

        self.matcher.display_matches(
            self.student
        )

    # ----------------------------------
    # Best Mentor
    # ----------------------------------
    def best_match(self):

        if not self.student:

            print(
                "\nPlease create a student profile first."
            )

            return

        self.matcher.display_best_match(
            self.student
        )

    # ----------------------------------
    # View Student
    # ----------------------------------
    def view_student(self):

        if self.student:

            self.matcher.display_student(
                self.student
            )

        else:

            print(
                "\nNo student profile available."
            )

    # ----------------------------------
    # View Mentors
    # ----------------------------------
    def view_mentors(self):

        if not self.matcher.mentors:

            print(
                "\nNo mentors available."
            )

            return

        print(
            "\n========== AVAILABLE MENTORS ==========\n"
        )

        for mentor in self.matcher.mentors:

            print(
                f"{mentor['ID']} | "
                f"{mentor['Name']} | "
                f"{mentor['Experience']} years"
            )

    # ----------------------------------
    # Menu
    # ----------------------------------
    def menu(self):

        while True:

            print("\n" + "=" * 60)
            print("             MENTOR–STUDENT MATCHER")
            print("=" * 60)

            print("1. Create Student Profile")
            print("2. Add Mentor")
            print("3. Find Mentor Matches")
            print("4. Find Best Mentor")
            print("5. View Student Profile")
            print("6. View Mentors")
            print("7. Exit")

            choice = input(
                "\nEnter Choice: "
            ).strip()

            if choice == "1":

                self.create_student()

            elif choice == "2":

                self.add_mentor()

            elif choice == "3":

                self.find_matches()

            elif choice == "4":

                self.best_match()

            elif choice == "5":

                self.view_student()

            elif choice == "6":

                self.view_mentors()

            elif choice == "7":

                print(
                    "\nThank you for using Mentor–Student Matcher."
                )

                break

            else:

                print(
                    "\nInvalid choice."
                )


# ----------------------------------
# Main
# ----------------------------------

if __name__ == "__main__":

    studio = MentorStudentStudio()

    studio.menu()
