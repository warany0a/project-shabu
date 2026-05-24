import os
from termcolor import colored

t_c = {}

def open_file_c(mun):

    os.system('cls')
    if mun == '1' : 
        file_t = 'time_01.txt'
    elif mun == '2' : 
        file_t = 'time_02.txt'
    elif mun == '3' :
        file_t = 'time_03.txt'
    elif mun == '4' : 
        file_t = 'time_04.txt'
    elif mun == '5' : 
        file_t = 'time_05.txt'
    elif mun == '6' : 
        file_t = 'time_06.txt'
    elif mun == '7' : 
        file_t = 'time_07.txt'
    elif mun == '8' : 
        file_t = 'time_08.txt'

    p_file = os.path.dirname(__file__)
    file_t = os.path.join(p_file,file_t)

    with open(file_t,encoding='utf-8') as t:
        for l in t :
            l = l.strip()

            name,line = l.split('=')
            t_c[name] = line

    check_name()


def check_name():

    os.system('cls')

    for n,l in t_c.items():
        if l != 'free' :
            print(f'โต๊ะที่ถูกจองไว้ : {n} = ผู้จองคือ : {l}')
    print(colored('กลับหน้าหลัก Enter','red'))
    go = input()
    return 'back'

def get_booked_tables(mun_file):
    file_t = f'time_0{mun_file}.txt'
    p_file = os.path.dirname(__file__)
    file_T = os.path.join(p_file, file_t)

    โต๊ะจอง = []
    with open(file_T, encoding='utf-8') as t:
        for l in t:
            l = l.strip()
            name, status = l.split('=')
            if status != 'free':
                โต๊ะจอง.append({'โต๊ะ': name, 'ชื่อ': status})
    return โต๊ะจอง
