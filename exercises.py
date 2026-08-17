students = ["ahmed1", "ahmed2", "not ahmed"]
foods = ("one","two","three")
home_town = {
    "city": "tubli",
    "state": "here",
    "population": "I dont know"
}

#0
example_list = lambda : print("\n".join(["1,1,1", "1,1,1", "1,1,1"]))
example_list()
#1
# def manage_students ():
#     students=["ahmed1", "ahmed2", "not ahmed"]
#     first_student = students[0]
#     last_student = students.pop()
#     print(first_student)
#     print(last_student)
# print('Exercise 1:')
# manage_students()

manage_students = lambda : (students[0],students[-1])
print('Exercise 1:', manage_students())

#2
# def combine_foods() :
#     meal = ""
#     for x in foods:
#         meal+=x+" "
#     return meal
# combine_foods()
# print('Exercise 2:')

combine_foods = lambda : " ".join(foods)
print('Exercise 2:', combine_foods())

#3
# def slice_foods ():
#     foods = ("one","two","three")
#     last_two_foods=foods[-2:]
#     print(last_two_foods)
# slice_foods()

slice_foods = lambda : foods[-2:]
print('Exercise 3:', slice_foods())

#4
hometown_info = lambda : (f"I was born in {home_town['city']}, {home_town['state']} - population of {home_town['population']}")
print('Exercise 4:', hometown_info())

#5
list_home_town_items = lambda : [(f"{key} = {value}") for key,value in home_town.items()]
print('Exercise 5:', list_home_town_items())