
import gurobipy as gp
from gurobipy import GRB
from dataclasses import dataclass
import random


# --------------------------------------------------
# Course catalog
# --------------------------------------------------

COURSES = {
    "MATH1151": {
        "hours": 5,
        "prereqs": []
    },
    "STAT3201": {
        "hours": 4,
        "prereqs": ["MATH1151"]
    },
    "WORLD1": {
        "hours": 4,
        "prereqs": []
    },
    "WORLD2": {
        "hours": 4,
        "prereqs": ["WORLD1"]
    },
    "WORLD3": {
        "hours": 4,
        "prereqs": ["WORLD1", "WORLD2"]
    }
}

# --------------------------------------------------
# Courses a student can come in with
# --------------------------------------------------

ELIGIBLE_COURSES = [
    "MATH1151",
    "MATH1152",
    "STAT3201",
    "CSE2221",
    "WORLD1",
    "WORLD2",
    "WORLD3"
]


# --------------------------------------------------
# Specializations
# --------------------------------------------------

SPECIALIZATIONS = {
    0: "Social_Science",
    1: "Biomedical",
    2: "Business",
    3: "Data_Visualization",
    4: "Computational"
}


# Placeholder degree requirements for testing.
# Replace these with actual requirements later.

SPECIALIZATION_REQUIREMENTS = {
    0: ["MATH1151"],
    1: ["MATH1151", "STAT3201"],
    2: ["MATH1151"],
    3: ["MATH1151", "STAT3201"],
    4: ["MATH1151", "STAT3201"]
}


# --------------------------------------------------
# Student data structure
# --------------------------------------------------

@dataclass
class Student:
    student_id: int
    incoming_credits: dict[str, int]
    credit_hours: int
    specialization: int

    def has_credit(self, course):
        return self.incoming_credits.get(course, 0) == 1


# --------------------------------------------------
# Recursive prerequisite closure
# --------------------------------------------------

def prereq_check(course, catalog):
    explored = set()
    current = set()

    def visit(current_course):
        if current_course in current:
            raise ValueError(
                f"Prereq recursion {current_course}"
            )

        if current_course in explored:
            return

        current.add(current_course)

        for prereq in catalog[current_course]["prereqs"]:
            visit(prereq)

        current.remove(current_course)
        explored.add(current_course)

    visit(course)

    return explored


# --------------------------------------------------
# Generate one student
# --------------------------------------------------

def generate_record(
    student_id,
    target_hours,
    specialization,
    catalog=COURSES,
    eligible_courses=None,
    rng=None
):
    if rng is None:
        rng = random.Random()

    eligible = (
        list(catalog)
        if eligible_courses is None
        else list(eligible_courses)
    )

    selected = set()
    candidate_courses = eligible.copy()

    rng.shuffle(candidate_courses)

    for course in candidate_courses:

        # Include the course and all its prerequisites.
        applicable = prereq_check(course, catalog)

        # Do not select courses outside the eligible set.
        if not applicable.issubset(eligible):
            continue

        # Only count courses not already selected.
        new_courses = applicable - selected

        new_hours = 0
        for c in new_courses:
            new_hours += catalog[c]["hours"]

        current_hours = 0
        for c in selected:
            current_hours += catalog[c]["hours"]

        # Add the bundle only if it fits.
        if current_hours + new_hours <= target_hours:
            selected.update(new_courses)

    # Convert selected courses into binary indicators.
    incoming = {}

    for course in catalog:
        if course in selected:
            incoming[course] = 1
        else:
            incoming[course] = 0

    total_hours = 0

    for c in selected:
        total_hours += catalog[c]["hours"]

    return Student(
        student_id=student_id,
        incoming_credits=incoming,
        credit_hours=total_hours,
        specialization=specialization
    )


# --------------------------------------------------
# Generate a population of students
# --------------------------------------------------

def generate_students(
    student_count,
    credit_levels,
    catalog=COURSES,
    specializations=SPECIALIZATIONS,
    seed=123456778,
    eligible_courses=None
):
    if not credit_levels:
        raise ValueError("credit_levels cannot be empty")

    if not specializations:
        raise ValueError("specializations cannot be empty")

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

            stu_specialization = rng.choice(
                list(specializations)
            )

            student = generate_record(
                student_id=len(students),
                target_hours=target,
                catalog=catalog,
                specialization=stu_specialization,
                rng=rng,
                eligible_courses=eligible_courses
            )

            students.append(student)

    return students


# --------------------------------------------------
# Build Gurobi optimization model
# --------------------------------------------------

def build_model(
    student,
    catalog=COURSES,
    max_semesters=8,
    max_hours=18
):
    model = gp.Model(
        f"Student_{student.student_id}"
    )

    courses = list(catalog)
    semesters = range(max_semesters)

    incoming = student.incoming_credits

    # Select requirements for this specialization.
    required = SPECIALIZATION_REQUIREMENTS[
        student.specialization
    ]

    # x[c,t] = 1 if course c is taken in semester t.
    x = model.addVars(
        courses,
        semesters,
        vtype=GRB.BINARY,
        name="x"
    )

    # y[t] = 1 if semester t is used.
    y = model.addVars(
        semesters,
        vtype=GRB.BINARY,
        name="y"
    )

    # ----------------------------------------------
    # Constraint 1: Course can be taken at most once.
    # Incoming-credit courses cannot be retaken.
    # ----------------------------------------------

    for c in courses:
        model.addConstr(
            gp.quicksum(
                x[c, t] for t in semesters
            ) <= 1 - incoming[c],
            name=f"course_once_{c}"
        )

    # ----------------------------------------------
    # Constraint 2: Required courses must be taken
    # unless incoming credit already satisfies them.
    # ----------------------------------------------

    for c in required:
        model.addConstr(
            gp.quicksum(
                x[c, t] for t in semesters
            ) == 1 - incoming[c],
            name=f"required_{c}"
        )

    # ----------------------------------------------
    # Constraint 3: Prerequisites must be satisfied.
    # ----------------------------------------------

    for c in courses:
        for p in catalog[c]["prereqs"]:
            for t in semesters:

                model.addConstr(
                    x[c, t] <= (
                        incoming[p]
                        + gp.quicksum(
                            x[p, k] for k in range(t)
                        )
                    ),
                    name=f"prereq_{p}_{c}_{t}"
                )

    # ----------------------------------------------
    # Constraint 4: Maximum semester credit hours.
    # ----------------------------------------------

    for t in semesters:
        model.addConstr(
            gp.quicksum(
                catalog[c]["hours"] * x[c, t]
                for c in courses
            ) <= max_hours * y[t],
            name=f"max_hours_{t}"
        )

    # ----------------------------------------------
    # Constraint 5: Semesters must be consecutive.
    # ----------------------------------------------

    for t in range(1, max_semesters):
        model.addConstr(
            y[t] <= y[t - 1],
            name=f"consecutive_{t}"
        )

    # ----------------------------------------------
    # Objective: Minimize semesters required.
    # ----------------------------------------------

    model.setObjective(
        gp.quicksum(
            y[t] for t in semesters
        ),
        GRB.MINIMIZE
    )

    return model, x, y


# --------------------------------------------------
# Generate students
# --------------------------------------------------

students = generate_students(
    student_count=10,
    credit_levels=[0, 4, 8, 12, 16, 20, 24, 28, 32],
    eligible_courses=list(COURSES)
)


# --------------------------------------------------
# Run optimization for every student
# --------------------------------------------------

results = []

for student in students:

    model, x, y = build_model(student)

    model.Params.OutputFlag = 0
    model.optimize()

    print("-" * 50)
    print(f"Student ID: {student.student_id}")

    print(
        "Specialization:",
        SPECIALIZATIONS[student.specialization]
    )

    print(
        "Incoming credit hours:",
        student.credit_hours
    )

    completed = [
        c for c, value in student.incoming_credits.items()
        if value == 1
    ]

    print("Incoming courses:", completed)

    if model.Status == GRB.OPTIMAL:

        optimal_semesters = int(round(model.ObjVal))

        print(
            "Optimal semesters:",
            optimal_semesters
        )

        schedule = {}

        for t in range(8):

            scheduled = [
                c for c in COURSES
                if x[c, t].X > 0.5
            ]

            if scheduled:
                schedule[t + 1] = scheduled

                print(
                    f"Semester {t + 1}: {scheduled}"
                )

        results.append({
            "student_id": student.student_id,
            "specialization": student.specialization,
            "incoming_hours": student.credit_hours,
            "optimal_semesters": optimal_semesters,
            "schedule": schedule,
            "runtime": model.Runtime
        })

    else:
        print("Optimization status:", model.Status)

        results.append({
            "student_id": student.student_id,
            "specialization": student.specialization,
            "incoming_hours": student.credit_hours,
            "optimal_semesters": None,
            "schedule": None,
            "runtime": model.Runtime
        })

    model.dispose()


# --------------------------------------------------
# Summary
# --------------------------------------------------

print("\nOptimization complete.")
print(f"Students processed: {len(results)}")

for result in results:
    print(
        f"Student {result['student_id']}: "
        f"{result['optimal_semesters']} semesters"
    )
