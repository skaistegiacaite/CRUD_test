clothes = [
    {'id':1,
    'brand': "nike",
    'type': 'shoes',
    'price':35
    },

    {'id': 2,
    'brand': "puma",
    'type':'hoddie',
    'price':40
    },

    {'id': 3,
    'brand': "bugatti",
    'type': 'shoes',
    'price':120
    }
]
id_counter = 3
while True:

    print("choose what you want to do")
    print("1.see shop items")
    print("2.add new items")
    print("3.edit items")
    print("4.delete items")
    print("5.exit shop")

    option = input()

    match option:
        case '1':
            print('jus pasirinkote perziureti prekes')
            for item in clothes:
                print(item)
        case '2':
            print('jus pasirinkote itraukti nauja preke')
            print('iveskite gamintoja')
            manufacturer = input()
            print('iveskite tipa')
            type = input()
            print('iveskite kaina')
            price = float(input())
            id_counter += 1
            item = {'id': id_counter, 'brand': manufacturer, 'type': type, 'price': price}
            clothes.append(item)

        case '3':
            print('jus pasirinkote redaguoti preke')
            print('iveskite id kuri norite redaguoti')
            edit_id = input()
            for i, item in enumerate(clothes):
                if str(item['id']) == edit_id:
                    print(item)
                    print('iveskite gamintoja')
                    clothes[i]['brand'] = input()
                    print('iveskite tipa')
                    clothes[i]['type'] = input()
                    print('iveskite kaina')
                    clothes[i]['price'] = float(input())
        case '4':
            print('jus pasirinkote istrinti preke')
            print('irasykite id kuri norite salinti')
            del_id = input()
            for item in clothes:
                if str(item['id']) == del_id:
                    clothes.remove(item)
                    break
        case '5':
            print('jus pasirinkote iseiti is parduotuves')
            break
        case _:
            print('pasitikrinkite ka ivedete')


















# numbers = [1,2,3,4,5,6,7,8,9]
# print(numbers)
# print(numbers[2])
# student = {'name':'Naglis', 'surname':'Mockevicius', 'age':35}
# student1 = {'name':'Veronika', 'surname':'Motuzaite', 'age':35}
# student2 = {'name':'Viktoras', 'surname':'Tadaras', 'age':35}

# print(student)
# print(student['name'])
# print(student['surname'])
# print(student['age'])

# students = []
# students.append(student)
# students.append(student1)
# students.append(student2)

# print(students)

# txt = input()
# print(f'jus pasakete {txt}')

# print("labas")
