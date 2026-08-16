"""
Mentor–Student Matcher
----------------------
File : mentor_student_matcher.py

Purpose
-------
Matches students with suitable mentors based on goals,
skills, interests, experience, and availability.

Features
--------
✔ Add Student
✔ Add Mentor
✔ Compare Student and Mentor Profiles
✔ Calculate Match Score
✔ Identify Matching Skills
✔ Identify Matching Interests
✔ Check Availability
✔ Rank Mentors
✔ Find Best Mentor
"""


class MentorStudentMatcher:

    def __init__(self):

        self.students = []
        self.mentors = []

    # ----------------------------------
    # Add Student
    # ----------------------------------
    def add_student(self,
                    student_id,
                    name,
                    goals,
                    skills,
                    interests,
                    availability):

        student = {

            "ID":
                student_id,

            "Name":
                name,

            "Goals":
                [
                    goal.strip().lower()
                    for goal in goals
                ],

            "Skills":
                [
                    skill.strip().lower()
                    for skill in skills
                ],

            "Interests":
                [
                    interest.strip().lower()
                    for interest in interests
                ],

            "Availability":
                [
                    time.strip().lower()
                    for time in availability
                ]

        }

        self.students.append(student)

        return student

    # ----------------------------------
    # Add Mentor
    # ----------------------------------
    def add_mentor(self,
                   mentor_id,
                   name,
                   expertise,
                   skills,
                   interests,
                   availability,
                   experience_years):

        mentor = {

            "ID":
                mentor_id,

            "Name":
                name,

            "Expertise":
                [
                    item.strip().lower()
                    for item in expertise
                ],

            "Skills":
                [
                    skill.strip().lower()
                    for skill in skills
                ],

            "Interests":
                [
                    interest.strip().lower()
                    for interest in interests
                ],

            "Availability":
                [
                    time.strip().lower()
                    for time in availability
                ],

            "Experience":
                experience_years

        }

        self.mentors.append(mentor)

        return mentor

    # ----------------------------------
    # Calculate List Match
    # ----------------------------------
    def list_match(self,
                   student_items,
                   mentor_items):

        student_set = set(
            student_items
        )

        mentor_set = set(
            mentor_items
        )

        if not student_set:

            return 0, []

        matching_items = (
            student_set.intersection(
                mentor_set
            )
        )

        score = (

            len(matching_items)
            /
            len(student_set)

        ) * 100

        return round(
            score,
            2
        ), sorted(
            matching_items
        )

    # ----------------------------------
    # Calculate Mentor Match Score
    # ----------------------------------
    def calculate_match(self,
                        student,
                        mentor):

        score = 0

        matching_details = {}

        # Goals vs Expertise
        goal_score, matching_goals = self.list_match(

            student["Goals"],

            mentor["Expertise"]

        )

        score += goal_score * 0.30

        matching_details["Matching Goals"] = (
            matching_goals
        )

        # Skills
        skill_score, matching_skills = self.list_match(

            student["Skills"],

            mentor["Skills"]

        )

        score += skill_score * 0.25

        matching_details["Matching Skills"] = (
            matching_skills
        )

        # Interests
        interest_score, matching_interests = self.list_match(

            student["Interests"],

            mentor["Interests"]

        )

        score += interest_score * 0.15

        matching_details["Matching Interests"] = (
            matching_interests
        )

        # Availability
        availability_score, matching_times = self.list_match(

            student["Availability"],

            mentor["Availability"]

        )

        score += availability_score * 0.20

        matching_details["Matching Availability"] = (
            matching_times
        )

        # Experience
        if mentor["Experience"] >= 5:

            score += 10

        elif mentor["Experience"] >= 3:

            score += 7

        elif mentor["Experience"] >= 1:

            score += 4

        matching_details["Experience"] = (
            mentor["Experience"]
        )

        return round(
            min(score, 100),
            2
        ), matching_details

    # ----------------------------------
    # Match Level
    # ----------------------------------
    def match_level(self,
                    score):

        if score >= 80:

            return "Excellent Match"

        elif score >= 65:

            return "Strong Match"

        elif score >= 50:

            return "Possible Match"

        return "Low Match"

    # ----------------------------------
    # Find Mentors
    # ----------------------------------
    def find_matches(self,
                     student):

        matches = []

        for mentor in self.mentors:

            score, details = self.calculate_match(

                student,

                mentor

            )

            matches.append({

                "Mentor ID":
                    mentor["ID"],

                "Mentor":
                    mentor["Name"],

                "Match Score":
                    score,

                "Match Level":
                    self.match_level(
                        score
                    ),

                "Matching Details":
                    details

            })

        return sorted(

            matches,

            key=lambda match:
            match["Match Score"],

            reverse=True

        )

    # ----------------------------------
    # Best Mentor
    # ----------------------------------
    def best_match(self,
                   student):

        matches = self.find_matches(
            student
        )

        if not matches:

            return None

        return matches[0]

    # ----------------------------------
    # Display Student
    # ----------------------------------
    def display_student(self,
                        student):

        print(
            "\n========== STUDENT PROFILE ==========\n"
        )

        for key, value in student.items():

            print(
                f"{key:<20}: {value}"
            )

    # ----------------------------------
    # Display Mentor
    # ----------------------------------
    def display_mentor(self,
                       mentor):

        print(
            "\n========== MENTOR PROFILE ==========\n"
        )

        for key, value in mentor.items():

            print(
                f"{key:<20}: {value}"
            )

    # ----------------------------------
    # Display Matches
    # ----------------------------------
    def display_matches(self,
                        student):

        matches = self.find_matches(
            student
        )

        if not matches:

            print(
                "\nNo mentors available."
            )

            return

        print(
            "\n========== MENTOR RECOMMENDATIONS ==========\n"
        )

        for index, match in enumerate(

                matches,

                start=1):

            print(
                f"{index}. "
                f"{match['Mentor']} | "
                f"Score: {match['Match Score']}% | "
                f"{match['Match Level']}"
            )

            details = match[
                "Matching Details"
            ]

            print(
                f"   Goals: "
                f"{details['Matching Goals']}"
            )

            print(
                f"   Skills: "
                f"{details['Matching Skills']}"
            )

            print(
                f"   Interests: "
                f"{details['Matching Interests']}"
            )

            print(
                f"   Availability: "
                f"{details['Matching Availability']}"
            )

            print()

    # ----------------------------------
    # Display Best Match
    # ----------------------------------
    def display_best_match(self,
                           student):

        match = self.best_match(
            student
        )

        if not match:

            print(
                "\nNo suitable mentor found."
            )

            return

        print(
            "\n========== BEST MENTOR ==========\n"
        )

        print(
            f"Mentor       : "
            f"{match['Mentor']}"
        )

        print(
            f"Match Score  : "
            f"{match['Match Score']}%"
        )

        print(
            f"Match Level  : "
            f"{match['Match Level']}"
        )

        details = match[
            "Matching Details"
        ]

        print(
            f"Goals        : "
            f"{details['Matching Goals']}"
        )

        print(
            f"Skills       : "
            f"{details['Matching Skills']}"
        )

        print(
            f"Interests    : "
            f"{details['Matching Interests']}"
        )

        print(
            f"Availability : "
            f"{details['Matching Availability']}"
        )


# ----------------------------------
# Example
# ----------------------------------

if __name__ == "__main__":

    matcher = MentorStudentMatcher()

    student = matcher.add_student(

        "S001",

        "Rahul",

        [
            "machine learning",
            "career development"
        ],

        [
            "python",
            "sql"
        ],

        [
            "artificial intelligence",
            "technology"
        ],

        [
            "evening",
            "weekend"
        ]

    )

    matcher.add_mentor(

        "M001",

        "Amit",

        [
            "machine learning",
            "career development"
        ],

        [
            "python",
            "sql",
            "tensorflow"
        ],

        [
            "artificial intelligence",
            "technology"
        ],

        [
            "evening",
            "weekend"
        ],

        6

    )

    matcher.add_mentor(

        "M002",

        "Priya",

        [
            "web development",
            "career development"
        ],

        [
            "javascript",
            "react"
        ],

        [
            "web development"
        ],

        [
            "morning"
        ],

        4

    )

    matcher.display_student(
        student
    )

    matcher.display_matches(
        student
    )

    matcher.display_best_match(
        student
    )
