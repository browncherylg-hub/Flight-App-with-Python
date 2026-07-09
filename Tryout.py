# \
# \'
# \n
import math


name_of_movie = ["king of boys", "hallelujah", "seraphim of jerusalem"]
place_of_interesr = ["Obudu Branch", "Ikogosi", "River Miger "]
print(name_of_movie)
print("hallelujah")
x = 1
course = "python programming"
course2 = "python \nprogramme"
course3 = "python \'programming"
len(course)
print(len(course))
print(course[0])
print(course[0:5])
print(course2)
print(course3)
print(len(course2[0:7]))
print(course[0:7])


first = "kolawole"
second = "emmanuel"
last = "shade"

full = f"{first} {second} {last}"
full2 = f"{len(first)} {len(second)}"
full3 = f"{len(first)} + {len(second)} + {len(last)}"

print(first)
print(second)
print(last)
print(full)

print(full2)
print(full3)
print("result" in full3)


subject = "literature english"
subject1 = "   agriculture"
subject2 = "physical education    "
print(subject.capitalize())
print(subject.find("ish"))
print(subject1.rstrip())
print(subject2.lstrip())
print(subject.lower())
print(subject1.replace("c", "v"))
print(subject.find("eng"))
print("vation" in subject2)
print("vulture" in subject1)


a = 7
b = 2.4
c = 1 + 2j
print(c)

x = 7 + 2
y = 9.9 * 0
print(x)
print(y)

z = (a) * (b)
print(z)

print(round(2.9))
print(abs(-2.2))
print(math.cos(90))


university = ("adewumi ajasin university", "federal polytechnic",
              "crowther college of education")
address = ("akungba", "ado-ekiti", "ondo town")
no_of_students = ("23,090", "25,098", "56,090")
position_of_tertiary = ("15th", "17th", "23rd")
