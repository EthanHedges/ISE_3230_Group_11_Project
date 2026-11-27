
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
    "CSE1223/1224": {
        "hours": 3,
        "prereqs": []
    },
    "MATH1152": {
        "hours": 5,
        "prereqs": ["MATH1151"]
    },
    "MATH2568": {
        "hours": 3,
        "prereqs": []
    },
    "ISE3230": {
        "hours": 3,
        "prereqs": ["MATH1152", "MATH2568", "CSE1223/1224"]
    },
    "CSE2221": {
        "hours": 4,
        "prereqs": ["CSE1223/1224"]
    },
    "CSE2231": {
        "hours": 4,
        "prereqs": ["CSE2221"]
    },
    "CSE2321": {
        "hours": 3,
        "prereqs": ["CSE2221", "MATH1151"]
    },
    "CSE2421/3430": {
        "hours": 4,
        "prereqs": ["CSE2231", "CSE2321"]
    },
    "CSE3241": {
        "hours": 3,
        "prereqs": ["CSE2231", "CSE2321"]
    },
    "CSE3244/5242": {
        "hours": 3,
        "prereqs": ["CSE3241", "CSE2421/3430"]
    },
    "CSE5243": {
        "hours": 3,
        "prereqs": ["CSE3241", "STAT3301"]
    },
    "CSE5544/ISE5760": {
        "hours": 3,
        "prereqs": ["STAT3301"]
    },
    "STAT3201": {
        "hours": 3,
        "prereqs": ["MATH1152"]
    },
    "STAT3202": {
        "hours": 4,
        "prereqs": ["STAT3201"]
    },
    "STAT3301": {
        "hours": 3,
        "prereqs": ["STAT3202"]
    },
    "STAT3302": {
        "hours": 3,
        "prereqs": ["STAT3301", "MATH2568"]
    },
    "STAT4620": {
        "hours": 2,
        "prereqs": ["STAT3302"]
    },
    "STAT3303": {
        "hours": 3,
        "prereqs": ["STAT3301"]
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
    },
    "LAUNCH_SEMINAR": {
        "hours": 1,
        "prereqs": []
    },
    "WRITING_GE": {
        "hours": 3,
        "prereqs": []
    },
    "MATHEMATICAL_GE": {
        "hours": 3,
        "prereqs": []
    },
    "PREFARTS_GE": {
        "hours": 3,
        "prereqs": []
    },
    "HISTORICAL_GE": {
        "hours": 3,
        "prereqs": []
    },
    "NATURALSCI_GE": {
        "hours": 4,
        "prereqs": []
    },
    "SOCIAL_GE": {
        "hours": 3,
        "prereqs": []
    },
    "RACE_GE": {
        "hours": 3,
        "prereqs": []
    },
    "THEME1": {
        "hours": 4,
        "prereqs": []
    },
    "THEME2": {
        "hours": 4,
        "prereqs": []
    },
    "REFLECT_SEMINAR": {
        "hours": 1,
        "prereqs": []
    },
    "ARTSSCI_SURVEY": {
        "hours": 1,
        "prereqs": []
    }
}

# --------------------------------------------------
# Courses every student requires
# --------------------------------------------------

SHARED_REQUIREMENTS = [
    "CSE1223/1224",
    "MATH1152",
    "MATH2568",
    "ISE3230",
    "CSE2221",
    "CSE2231",
    "CSE2321",
    "CSE2421/3430",
    "CSE3241",
    "CSE3244/5242",
    "CSE5243",
    "CSE5544/ISE5760",
    "STAT3201",
    "STAT3202",
    "STAT3301",
    "STAT3302",
    "STAT4620",
    "STAT3303",
    "WORLD1",
    "WORLD2",
    "WORLD3",
    "LAUNCH_SEMINAR",
    "WRITING_GE",
    "MATHEMATICAL_GE",
    "PREFARTS_GE",
    "HISTORICAL_GE",
    "NATURALSCI_GE",
    "SOCIAL_GE",
    "RACE_GE",
    "THEME1",
    "THEME2",
    "REFLECT_SEMINAR",
    "ARTSSCI_SURVEY"
]

# --------------------------------------------------
# Courses a student can come in with
# --------------------------------------------------

ELIGIBLE_COURSES = [
    "MATH1151",
    "MATH1152",
    "CSE1223/1224",
    "BIO1113",
    "CHEM1110/1210",
    "WRITING_GE",
    "MATHEMATICAL_GE",
    "PREFARTS_GE",
    "HISTORICAL_GE",
    "NATURALSCI_GE",
    "SOCIAL_GE",
    "RACE_GE",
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
    # Social_science
    0: {
        "required":[],
        "groups": [
            {
                "name": "Overview_Research_Methods",
                "courses": ["COMM3160", "POLISCI4781", "PSYCH2300", "SOCIOL3487"],
                "choose": 1
            },
            {
                "name": "Electives",
                "courses": ["ANTHRO5650", "ANTHRO5651", "COMM3263", "ECON4050",
                            "ECON5410", "ECON5420", "GEOG5200", "GEOG5201",
                            "GEOG5210", "GEOG5222", "GEOG5223", "GEO5225",
                            "GEOG5226", "POLISCI3780", "PSYCH4511"],
                "choose": 3
            },
            {
                "name": "Undergraduate Research",
                "courses": ["DEPT 4998/4999"],
                "choose": 1
            },
            {
                "name": "Capstone Course",
                "courses": ["STAT4911"],
                "choose": 1
            }
        ]
    },
    # TODO: Make the ones below look like the one above and add the courses.
    # Biomedical
    1: { 
        "required":[],
        "groups": [
            {
                "name": "Biology",
                "courses": ["BIO1113"],
                "choose": 1
            },
            {
                "name": "General Chemistry",
                "courses": ["CHEM1110/1210"],
                "choose": 1
            },
            {
                "name": "Molecular Genetics",
                "courses": ["MOLGEN4500/4606"],
                "choose": 1
            },
            {
                "name": "Bioinformatics",
                "courses": ["BMI5710"],
                "choose": 1
            },
            {
                "name": "Public Health Analytics",
                "courses": ["PUBHLTH5015"],
                "choose": 1
            },
            {
                "name": "Elective",
                "courses": ["BMI5730", "BMI5740", "BMI5750", "BMI5760"
                            "BMI5770", "BMI5780", "PUBHBIO528",
                            "PUBHEPI5421", "GEOG5226"],
                "choose": 1
            }
        ]
    },
    # Business
    2: {
        "required":[],
        "groups": [
            {
                "name": "Principles of Microeconmics",
                "courses": ["ECON2001"],
                "choose": 1
            },
            {
                "name": "Principles of Microeconmics",
                "courses": ["ECON2002"],
                "choose": 1
            },
            {
                "name": "Principles of Microeconmics",
                "courses": ["ECON2001"],
                "choose": 1
            },
            {
                "name": "Business Analytics Immersion Course",
                "courses": ["BUSADM3630.05"],
                "choose": 1
            },
            {
                "name": "Business Analytics Immersion Project",
                "courses": ["BUSADM3632.05"],
                "choose": 1
            },
            {
                "name": "Electives",
                "courses": ["BUSFIN3120", "BUSFIN3220", "BUSFIN3222", "BUSFIN3250",
                            "BUSFIN4201", "ACCTMIS200", "ACCTMIS3600", "ACCTMIS4210",
                            "ACCTMIS4310", "ACCTMIS4650", "BUSML3150", "BUSML3250",
                            "BUSML4202", "BUSML4210", "BUSML4211", "BUSML4212"
                            "BUSOBA3230", "BUSOBA4250", "BUSOBA4251", "BUSML3380",
                            "BUSML4382", "BUSML4368"],
                "choose": 3
            }
        ]
    },
    # Data Visualization
    3: {
        "required":[],
        "groups": [
            {
                "name": "Information Design",
                "courses": ["DESIGN5505"],
                "choose": 1
            },
            {
                "name": "Interactive Arts Media",
                "courses": ["ACCAD5141"],
                "choose": 1
            },
            {
                "name": "Trends in Data Visualization",
                "courses": ["ACCAD5150"],
                "choose": 1
            },
            {
                "name": "Capstone Course",
                "courses": ["STAT4911"],
                "choose": 1
            }
        ]
    },
    # Computational
    4: {
        "required":[],
        "groups": [
            {
                "name": "Introduction to Linguistics",
                "courses": ["LING2000"],
                "choose": 1
            },
            {
                "name": "Electives",
                "courses": ["CSE3461", "CSE4471", "CSE5472/5473", "CSE2331",
                            "CSE3521", "CSE5245", "CSE5523", "CSE5524",
                            "CSE5526", "CSE2331", "CSE2431", "CSE3901/3902/3903",
                            "CSE5245", "CSE5361", "CSE5441", "LNIG5801",
                            "LING5802", "CSE5525", "LING4100", "LING4200"
                            "LING4300", "LING4400"],
                "choose": 4
            },
            {
                "name": "Capstone Course",
                "courses": ["CSE591X", "STAT4911"],
                "choose": 1
            }
        ]
    }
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
    spec_req = SPECIALIZATION_REQUIREMENTS[
        student.specialization
    ]

    required = set(SHARED_REQUIREMENTS)

    required.update(spec_req["required"])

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

    for course in courses:
        total = 0

        for t in semesters:
            total += x[course, t]

        model.addConstr(
            total <= 1 - incoming[course],
            name=f"course_once_{course}"
        )

    # ----------------------------------------------
    # Constraint 2: Required courses must be taken
    # unless incoming credit already satisfies them.
    # ----------------------------------------------

    for course in required:
        # build all required courses by semester
        total = gp.quicksum(x[course, t] for t in semesters)
        # ensures that a course they came with credit for don't appear.
        model.addConstr(
            total == 1 - incoming[course],
            name=f"required_{course}"
        )

    # ----------------------------------------------
    # Constraint 3: Specialization requirements must
    # be taken unless incoming credit.
    # ----------------------------------------------

    for group in spec_req["groups"]:
        completed = 0

        for course in group["courses"]:
            # the incoming courses were done already
            completed += incoming[course]
            # group up all the rest
            for t in semesters:
                completed += x[course, t]
        model.addConstr(
            completed >= group["choose"],
            name=group["name"]
        )

    # ----------------------------------------------
    # Constraint 4: Prerequisites must be satisfied.
    # ----------------------------------------------

    for course in courses:
        for prereq in catalog[course]["prereqs"]:
            for t in semesters:
                completed = incoming[prereq]

                for previous in range(t):
                    completed += x[prereq, previous]
                model.addConstr(
                    x[course, t] <= completed,
                    name=f"prereq_{prereq}_{course}_{t}"
                )

    # ----------------------------------------------
    # Constraint 5: Maximum semester credit hours.
    # ----------------------------------------------

    for t in semesters:
        total_hours = 0

        for course in courses:
            total_hours += catalog[course]["hours"]*x[course, t]

        model.addConstr(
            total_hours <= max_hours * y[t],
            name=f"max_hours_{t}"
        )

    # ----------------------------------------------
    # Constraint 6: Semesters must be consecutive.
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
