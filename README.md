# ISE 3230 Group 11 Project

A repository containing the code and data used to answer our project's problem.

## Group Members

Lucas Dotson (dotson.283)

Ethan Hedges (hedges.163)

Claire Manalo (manalo.18)

## Requirements

- Python (written with version 3.12.14)
- Gurobi Optimizer Version 13.0.3
- GurboiPy Package
- Dataclass Package
- Random Package

The user must have a valid GurobiPy license to run this code.

## About the program

The python program generates a number of optimized student schedules based on the
Ohio State University's Data Analytics specializations; the model optimizes the
required amount of time a student needs to receive a degree for their specialization.

Student's differ by their incoming credits which can be explained by AP credit or
a college transfer. The model assumes that these students will not take a break
between semesters and that they do not fail a single course. The specialization
and incoming credit count is randomized per student to investigate a wide range
of possible student circumstances. 

The Gurobi optimizer focuses on reducing the number of semesters a student needs
to be enrolled for them to complete their degree excluding summer or winter terms.
Students cannot go beyond 18 credits in a single semester and must complete
prerequisites before taking a course.
