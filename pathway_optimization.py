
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
        "prereqs": ["LAUNCH_SEMINAR"]
    },
    "ARTSSCI_SURVEY": {
        "hours": 1,
        "prereqs": []
    },
    "COMM3160": {
        "hours": 4,
        "prereqs": []
    },
    "POLISCI4781": {
        "hours": 3,
        "prereqs": ["MATH1151"]
    },
    "PSYCH2300": {
        "hours": 3,
        "prereqs": []
    },
    "SOCIOL3487": {
        "hours": 3,
        "prereqs": []
    },
    "ANTHRO5650": {
        "hours": 3,
        "prereqs": []
    },
    "ANTHRO5651": {
        "hours": 3,
        "prereqs": []
    },
    "COMM3163": {
        "hours": 4,
        "prereqs": []
    },
    "ECON4001": {
        "hours": 3,
        "prereqs": ["ECON2001"]
    },
    "ECON4050": {
        "hours": 3,
        "prereqs": ["ECON4001"]
    },
    "ECON5410": {
        "hours": 3,
        "prereqs": []
    },
    "ECON5420": {
        "hours": 3,
        "prereqs": ["ECON5410"]
    },
    "GEOG5200": {
        "hours": 3,
        "prereqs": []
    },
    "GEOG5201": {
        "hours": 3,
        "prereqs": ["GEOG5200"]
    },
    "GEOG5210": {
        "hours": 3,
        "prereqs": []
    },
    "GEOG5222": {
        "hours": 3,
        "prereqs": []
    },
    "GEOG5223": {
        "hours": 3,
        "prereqs": ["GEOG5222"]
    },
    "GEO5225": {
        "hours": 3,
        "prereqs": []
    },
    "GEOG5226": {
        "hours": 3,
        "prereqs": []
    },
    "POLISCI3780": {
        "hours": 3,
        "prereqs": []
    },
    "PSYCH2220": {
        "hours": 3,
        "prereqs": []
    },
    "PSYCH4511": {
        "hours": 3,
        "prereqs": ["PSYCH2220"]
    },
    "SOCIOL4650": {
        "hours": 3,
        "prereqs": []
    },
    "DEPT 4998/4999": {
        "hours": 3,
        "prereqs": []
    },
    "STAT4911": {
        "hours": 4,
        "prereqs": ["STAT4620"]
    },
    "BIO1113": {
        "hours": 4,
        "prereqs": []
    },
    "CHEM1110/1210": {
        "hours": 5,
        "prereqs": []
    },
    "CHEM1210": {
        "hours": 4,
        "prereqs": []
    },
    "BMI5710": {
        "hours": 3,
        "prereqs": []
    },
    "MOLGEN4500": {
        "hours": 3,
        "prereqs": ["BIO1113"]
    },
    "MOLGEN4606": {
        "hours": 4,
        "prereqs": ["BIO1113"]
    },
    "PUBHLTH5015": {
        "hours": 3,
        "prereqs": []
    },
    "BMI5720": {
        "hours": 3,
        "prereqs": []
    },
    "BMI5730": {
        "hours": 3,
        "prereqs": []
    },
    "BMI5740": {
        "hours": 3,
        "prereqs": []
    },
    "BMI5750": {
        "hours": 3,
        "prereqs": []
    },
    "BMI5760": {
        "hours": 3,
        "prereqs": []
    },
    "BMI5770": {
        "hours": 3,
        "prereqs": []
    },
    "PUBHEPI5420": {
        "hours": 3,
        "prereqs": []
    },
    "PUBHBIO5280": {
        "hours": 2,
        "prereqs": ["MATH1151"]
    },
    "PUBHEPI5421": {
        "hours": 3,
        "prereqs": ["MATH1152"]
    },
    "ECON2001": {
        "hours": 3,
        "prereqs": []
    },
    "ECON2002": {
        "hours": 3,
        "prereqs": []
    },
    "BUSADM3630.05": {
        "hours": 3,
        "prereqs": []
    },
    "BUSADM3632.05": {
        "hours": 3,
        "prereqs": []
    },
    "BUSFIN3120": {
        "hours": 3,
        "prereqs": ["ACCTMIS2000", "ECON2001"]
    },
    "BUSFIN3220": {
        "hours": 3,
        "prereqs": ["ECON2001", "ECON2002", "ACCTMIS2200"]
    },
    "ACCTMIS2200": {
        "hours": 3,
        "prereqs": []
    },
    "ACCTMIS2300": {
        "hours": 3,
        "prereqs": []
    },
    "BUSFIN3222": {
        "hours": 3,
        "prereqs": ["BUSFIN3120", "ACCTMIS2200"]
    },
    "BUSFIN3250": {
        "hours": 3,
        "prereqs": ["BUSFIN3220"]
    },
    "BUSFIN4201": {
        "hours": 1.5,
        "prereqs": ["BUSFIN3220", "ACCTMIS2200", "ACCTMIS2300", "BUSMGT2320", "BUSMGT2321"]
    },
    "BUSMGT2320": {
        "hours": 3,
        "prereqs": []
    },
    "BUSMGT2321": {
        "hours": 1.5,
        "prereqs": []
    },
    "ACCTMIS2000": {
        "hours": 3,
        "prereqs": []
    },
    "ACCTMIS3600": {
        "hours": 3,
        "prereqs": ["ACCTMIS3200",  "BUSMHR2292"]
    },
    "BUSMHR2292": {
        "hours": 3,
        "prereqs": []
    },
    "ACCTMIS3200": {
        "hours": 3,
        "prereqs": []
    },
    "ACCTMIS3201": {
        "hours": 3,
        "prereqs": ["ACCTMIS3200"]
    },
    "ACCTMIS4210": {
        "hours": 3,
        "prereqs": ["ACCTMIS3201", "BUSMHR2292"]
    },
    "ACCTMIS4310": {
        "hours": 3,
        "prereqs": ["ACCTMIS3300", "BUSMHR2292"]
    },
    "ACCTMIS3300": {
        "hours": 3,
        "prereqs": ["ACCTMIS2300", "BUSMGT2320"]
    },
    "ACCTMIS4650": {
        "hours": 3,
        "prereqs": ["CSE3232", "BUSMGT2320"]
    },
    "CSE3232": {
        "hours": 3,
        "prereqs": ["CSE3241"]
    },
    "ACCTMIS5000": {
        "hours": 3,
        "prereqs": ["ISE2040"]
    },
    "ISE2040": {
        "hours": 2,
        "prereqs": []
    },
    "BUSML3150": {
        "hours": 3,
        "prereqs": []
    },
    "BUSML3250": {
        "hours": 3,
        "prereqs": ["ECON2001", "ECON2002"]
    },
    "BUSML4202": {
        "hours": 3,
        "prereqs": ["BUSML3250", "ACCTMIS2200", "ACCTMIS2300", "BUSMGT2320", "BUSMHR2292"]
    },
    "BUSML4210": {
        "hours": 1.5,
        "prereqs": ["BUSML4201", "BUSML4202", "BUSMHR2292"]
    },
    "BUSML4201": {
        "hours": 3,
        "prereqs": ["BUSML3250", "ACCTMIS2200", "ACCTMIS2300", "BUSMHR2292"]
    },
    "BUSML4211": {
        "hours": 1.5,
        "prereqs": ["BUSML4201", "BUSMHR2292"]
    },
    "BUSML4212": {
        "hours": 1.5,
        "prereqs": ["BUSML4201", "BUSML4202", "BUSMHR2292"]
    },
    "BUSOBA3230": {
        "hours": 3,
        "prereqs": ["ECON2001", "ECON2002"]
    },
    "BUSOBA4250": {
        "hours": 3,
        "prereqs": ["BUSMGT2320", "BUSMGT2321", "BUSOBA3230", "ACCTMIS2200", "ACCTMIS2300", "BUSMHR2292"]
    },
    "BUSOBA4251": {
        "hours": 3,
        "prereqs": ["BUSOBA4250"]
    },
    "BUSML3380": {
        "hours": 1.5,
        "prereqs": ["ECON2001", "ECON2002"]
    },
    "BUSML4380": {
        "hours": 1.5,
        "prereqs": ["BUSML3380"]
    },
    "BUSML4382": {
        "hours": 3,
        "prereqs": ["BUSML4380", "BUSMGT2320", "BUSMGT2321", "BUSMHR2292"]
    },
    "BUSML4380": {
        "hours": 1.5,
        "prereqs": []
    },
    "BUSML4386": {
        "hours": 1.5,
        "prereqs": ["BUSML3380", "ACCTMIS2200", "ACCTMIS2300", "BUSMGT2320", "BUSMGT2321", "BUSMHR2292"]
    },
    "DESIGN5505": {
        "hours": 3,
        "prereqs": []
    },
    "ACCAD5141": {
        "hours": 3,
        "prereqs": []
    },
    "ACCAD5150": {
        "hours": 3,
        "prereqs": []
    },
    "LING2000": {
        "hours": 3,
        "prereqs": []
    },
    "CSE3461": {
        "hours": 3,
        "prereqs": ["CSE2421/3430"]
    },
    "CSE4471": {
        "hours": 3,
        "prereqs": ["CSE2231", "CSE2321"]
    },
    "CSE5472": {
        "hours": 3,
        "prereqs": ["CSE3901/3902/3903", "CSE3461"]
    },
    "CSE5473": {
        "hours": 3,
        "prereqs": ["CSE3461"]
    },
    "CSE2331": {
        "hours": 3,
        "prereqs": ["CSE2231", "CSE2321", "STAT3460"]
    },
    "STAT3460": {
        "hours": 3,
        "prereqs": ["MATH1152"]
    },
    "CSE3521": {
        "hours": 3,
        "prereqs": ["CSE2331"]
    },
    "CSE5245": {
        "hours": 3,
        "prereqs": ["CSE2331"]
    },
    "CSE5523": {
        "hours": 3,
        "prereqs": ["CSE3521", "STAT3460", "MATH2568"]
    },
    "CSE5524": {
        "hours": 3,
        "prereqs": ["CSE2331"]
    },
    "CSE5526": {
        "hours": 3,
        "prereqs": ["CSE3521"]
    },
    "CSE2431": {
        "hours": 3,
        "prereqs": ["CSE2421/3430"]
    },
    "CSE3901/3902/3903": {
        "hours": 4,
        "prereqs": ["CSE2231", "CSE2321", "CSE2421/3430"]
    },
    "CSE5245": {
        "hours": 3,
        "prereqs": ["CSE2331"]
    },
    "CSE5361": {
        "hours": 3,
        "prereqs": ["CSE2231", "MATH2568", "MATH1151"]
    },
    "CSE5441": {
        "hours": 3,
        "prereqs": ["CSE2231", "CSE2321", "CSE2421/3430"]
    },
    "LING5801": {
        "hours": 3,
        "prereqs": ["CSE3321"]
    },
    "LING5802": {
        "hours": 3,
        "prereqs": ["LING5801"]
    },
    "CSE5525": {
        "hours": 3,
        "prereqs": ["CSE3521", "STAT3460", "CSE5522"]
    },
    "CSE5522": {
        "hours": 3,
        "prereqs": ["CSE3521"]
    },
    "LING4100": {
        "hours": 3,
        "prereqs": ["LING2000"]
    },
    "LING4200": {
        "hours": 3,
        "prereqs": ["LING2000"]
    },
    "LING4300": {
        "hours": 3,
        "prereqs": ["LING2000"]
    },
    "LING4400": {
        "hours": 3,
        "prereqs": ["LING2000"]
    },
    "CSE591X": {
        "hours": 4,
        "prereqs": []
    },
    "CSE3321": {
        "hours": 3,
        "prereqs": ["CSE2231", "CSE2421/3430", "CSE2331", "MATH3345"]
    },
    "MATH3345": {
        "hours": 3,
        "prereqs": ["CSE2321", "MATHEMATICAL_GE"]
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
    "ECON2001",
    "ECON2002",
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
        "required": [],
        "groups": [
            {
                "name": "Overview_Research_Methods",
                "courses": ["COMM3160", "POLISCI4781", "PSYCH2300", "SOCIOL3487"],
                "choose": 1
            },
            {
                "name": "Electives",
                "courses": ["ANTHRO5650", "ANTHRO5651", "COMM3163", "ECON4050",
                            "ECON5410", "ECON5420", "GEOG5200", "GEOG5201",
                            "GEOG5210", "GEOG5222", "GEOG5223", "GEO5225",
                            "GEOG5226", "POLISCI3780", "PSYCH4511", "SOCIOL4650"],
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
        "required": [],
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
                "courses": ["MOLGEN4500"],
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
                "courses": ["BMI5720", "BMI5730", "BMI5740", "BMI5750", "BMI5760",
                            "BMI5770", "PUBHEPI5420", "PUBHBIO5280",
                            "PUBHEPI5421", "GEOG5226"],
                "choose": 1
            }
        ]
    },
    # Business
    2: {
        "required": [],
        "groups": [
            {
                "name": "Principles of Microeconomics",
                "courses": ["ECON2001"],
                "choose": 1
            },
            {
                "name": "Principles of Microeconomics",
                "courses": ["ECON2002"],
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
                            "BUSFIN4201", "ACCTMIS2000", "ACCTMIS3600", "ACCTMIS4210",
                            "ACCTMIS4310", "ACCTMIS4650", "ACCTMIS5000", "BUSML3150", "BUSML3250",
                            "BUSML4202", "BUSML4210", "BUSML4211", "BUSML4212",
                            "BUSOBA3230", "BUSOBA4250", "BUSOBA4251", "BUSML3380",
                            "BUSML4382", "BUSML4386"],
                "choose": 3
            }
        ]
    },
    # Data Visualization
    3: {
        "required": [],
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
        "required": [],
        "groups": [
            {
                "name": "Introduction to Linguistics",
                "courses": ["LING2000"],
                "choose": 1
            },
            {
                "name": "Electives",
                "courses": ["CSE3461", "CSE4471", "CSE5472", "CSE5473", "CSE2331",
                            "CSE3521", "CSE5245", "CSE5523", "CSE5524",
                            "CSE5526", "CSE2331", "CSE2431", "CSE3901/3902/3903",
                            "CSE5245", "CSE5361", "CSE5441", "LING5801",
                            "LING5802", "CSE5525", "LING4100", "LING4200",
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
# Recursive prerequisite checker
# --------------------------------------------------

def prereq_check(course, catalog):
    explored = set()
    current = set()

    def visit(current_course):
        # prevent recursive course requirements
        if current_course in current:
            raise ValueError(
                f"Prereq recursion {current_course}"
            )

        # don't add a course twice to the pre-reqs
        if current_course in explored:
            return

        current.add(current_course)

        # also check the prerequisites of the course that's being added.
        for prereq in catalog[current_course]["prereqs"]:
            visit(prereq)

        # take out the prerequisite to signal it's done and add it to the bundle.
        current.remove(current_course)
        explored.add(current_course)

    visit(course)

    return explored


# --------------------------------------------------
# Generate one student
# Params:
# student_id - unique integer for student
# target_hours - the number of hours the student's
# incoming credit count should try to reach
# specialization - integer that denotes one of the
# specializations
# catalog - the list of all courses for this program
# eligible_courses - the list of courses that a
# student can receive credit for before entering OSU
# rng - random seeding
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

    # default to all courses if not defined.
    # mainly for debugging.
    eligible = (
        list(catalog)
        if eligible_courses is None
        else list(eligible_courses)
    )

    selected = set()
    candidate_courses = eligible.copy()

    # shuffle the list of courses the student can receive
    # credit for.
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

    # add up all hours a student is entering with.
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
# Params:
# student_count - how many students to generate.
# credit_levels - list of target hours that the
# students will be split between for incoming credit.
# catalog - course list
# specializations - dictionary of specializations,
# key is an integer, value is the name.
# seed - seed for randomization
# eligible_courses - list of courses that a student
# can have credit for before entering OSU.
# --------------------------------------------------

def generate_students(
    student_count,
    credit_levels,
    catalog=COURSES,
    specializations=SPECIALIZATIONS,
    seed=123456778,
    eligible_courses=None
):
    # Suggested error proofing by GPT-6 during debugging
    if not credit_levels:
        raise ValueError("credit_levels cannot be empty")

    if not specializations:
        raise ValueError("specializations cannot be empty")

    # establish the randomizer
    rng = random.Random(seed)
    students = []

    # split the student count across the various target_hours
    students_per_level = student_count // len(credit_levels)
    left_over = student_count % len(credit_levels)

    # target is the number of hours to aim for
    for i, target in enumerate(credit_levels):

        # Give an extra student to the credit levels if
        # there is an uneven split of students. This
        # is based on the remainder.
        if i < left_over:
            extra = 1
        else:
            extra = 0

        level_count = students_per_level + extra

        for _ in range(level_count):

            # generate a random specialization per student.
            stu_specialization = rng.choice(
                list(specializations)
            )

            #generate the student.
            student = generate_record(
                student_id=len(students),
                target_hours=target,
                catalog=catalog,
                specialization=stu_specialization,
                rng=rng,
                eligible_courses=eligible_courses
            )

            # add the student to the list.
            students.append(student)

    return students


# --------------------------------------------------
# Build Gurobi optimization model
# Params:
# student - student data class
# catalog - the course catalog in this program
# max_semesters - stops at 4 years
# max_hours - maximum hour count per semester.
# --------------------------------------------------

def build_model(
    student,
    catalog=COURSES,
    max_semesters=8,
    max_hours=18
):
    # initialize model for this student.
    model = gp.Model(
        f"Student_{student.student_id}"
    )

    courses = list(catalog)
    # convert to a list of 1-max_semesters.
    semesters = range(max_semesters)

    incoming = student.incoming_credits

    # Select requirements for this specialization.
    spec_req = SPECIALIZATION_REQUIREMENTS[
        student.specialization
    ]

    # Courses that all students must take.
    required = set(SHARED_REQUIREMENTS)

    # If there are courses that must be taken by a particular
    # specialization, then add them here.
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
        total = 0

        for t in semesters:
            total += x[course, t]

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
# create a list of students that can be passed
# to the gurobi optimizer.
# --------------------------------------------------

students = generate_students(
    student_count=100,
    credit_levels=[0, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40],
    eligible_courses=ELIGIBLE_COURSES
)


# --------------------------------------------------
# Run optimization for every student
# --------------------------------------------------

results = []

for student in students:

    # create the model and optimize.

    model, x, y = build_model(student)

    model.Params.OutputFlag = 0
    model.optimize()

    # separator and id
    print("-" * 50)
    print(f"Student ID: {student.student_id}")

    # specialization
    print("Specialization:", SPECIALIZATIONS[student.specialization])

    # incoming credit
    print("Incoming credit hours:", student.credit_hours)

    # list out which courses the student enters with
    completed = []

    for course in student.incoming_credits:
        if student.incoming_credits[course] == 1:
            completed.append(course)

    print("Incoming courses:", completed)

    # check optimality and print the results
    if model.Status == GRB.OPTIMAL:

        optimal_semesters = int(round(model.ObjVal))

        print("Optimal semesters:", optimal_semesters)

        schedule = {}

        for t in range(8):
            # courses in a semester
            scheduled = []

            for course in COURSES:
                if x[course, t].X > 0.5:
                    scheduled.append(course)

            if len(scheduled) > 0:
                schedule[t + 1] = scheduled
                print(f"Semester {t + 1}: {scheduled}")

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

# print out the number of semesters each student needed.
print("\nOptimization complete.")
print(f"Students processed: {len(results)}")

for result in results:
    print(f"Student {result['student_id']}: {result['optimal_semesters']} semesters")
