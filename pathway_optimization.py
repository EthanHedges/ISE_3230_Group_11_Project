import gurobipy as gp
from gurobipy import GRB
from dataclasses import dataclass
import random

"""
Course catalog
includes credit hours and prereqs
courses that a student can have credit for before attending.
"""
COURSES = {
    "MATH1151": {"hours": 5, "prereqs": []},
    # this is just an example and may be wrong tbh
    "STAT3201": {"hours": 4, "prereqs": ["MATH1151"]}
}

SPECIALIZATIONS = {
    0: "Social_Science",
    1: "Biomedical",
    2: "Business",
    3: "Data_Visualization",
    4: "Computational"
}


@dataclass
class Student:
    student_id: int
    incoming_credits: dict[str, int]
    credit_hours: int
    specialization: int
    
    def has_credit(self, course):
        return self.incoming_credits.get(course, 0) == 1


"""
Recursive prereq check
"""


def prereq_check(course, catalog):
    explored = set()
    current = set()

    def visit(current_course):
        if current_course in current:
            raise ValueError(f"Prereq recursion {current_course}")
        if current_course in explored:
            return

        current.add(current_course)

        for preq in catalog[current_course]["prereqs"]:
            visit(preq)

        current.remove(current_course)
        explored.add(current_course)

    visit(course)
    return explored


"""
Make a single student and try to get as close
to an hour count as possible using the courses
in the catalog
"""


def generate_record(student_id, 
                    target_hours,
                    specialization,
                    catalog=COURSES,
                    eligible_courses=None, 
                    rng=None):
    rng = rng or random.RANDOM()

    eligible = (
        list(catalog)
        if eligible_courses is None
        else list(eligible_courses)
    )

    selected = set()
    candidate_courses = eligible.copy()
    rng.shuffle(candidate_courses)

    for course in candidate_courses:
        # this part checks to see based on the ordering whether a student should get credit or not.
        applicable = prereq_check(course, catalog)

        if not applicable.issubset(eligible):
            continue

        new_courses = applicable - selected

        new_hours = 0

        for c in new_courses:
            new_hours += catalog[c]["hours"]

        current_hours = 0

        for c in selected:
            current_hours += catalog[c]["hours"]

        if current_hours + new_hours <= target_hours:
            selected.update(new_courses)

    incoming = {}

    for course in catalog:
        if course in selected:
            incoming[course] = 1
        else:
            incoming[course] = 0

    total_hours = 0

    for c in selected:
        total_hours += catalog[c]["hours"]

    return Student(student_id=student_id,
                   incoming_credits=incoming,
                   credit_hours=total_hours,
                   specialization=specialization)


def generate_students(
    student_count,
    credit_levels,
    catalog=COURSES,
    specializations=SPECIALIZATIONS
    seed=123456778,
    eligible_courses=None
):
    rng = random.Random(seed)
    students = []
    students_per_level = student_count // len(credit_levels)
    left_over = student_count % len(credit_levels)

    for i, target in enumerate(credit_levels):
        if i < left_over:
            extra = 1
        else:
            extra = 0
        level_count = students_per_level + extra
        for _ in range(level_count):
            stu_specialization = rng.choice(list(specializations))
            student = generate_record(
                student_id=len(students),
                target_hours=target,
                catalog=catalog,
                specialization=stu_specialization
                rng=rng,
                eligible_courses=eligible_courses)
            students.append(student)
    return students


students = generate_students(
    student_count=10,
    credit_levels=[0, 4, 8, 12, 16, 20, 24, 28, 32],
    eligible_courses=COURSES
)

for student in students[:5]:
    completed = [
        c for c, v in student.incoming_credits.items()
        if v == 1
    ]
    print(student.student_id, student.credit_hours, completed)
