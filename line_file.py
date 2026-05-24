import time,os

def get_free_tables(mun_file):
    file_t = f'time_0{mun_file}.txt'
    p_file = os.path.dirname(__file__)
    file_T = os.path.join(p_file, file_t)
    
    โต๊ะว่าง = []
    with open(file_T, encoding='utf-8') as t:
        for l in t:
            l = l.strip()
            name, status = l.split('=')
            if status == 'free':
                โต๊ะว่าง.append(name)
    return โต๊ะว่าง

def book_table(mun_file, table, customer_name):
    file_t = f'time_0{mun_file}.txt'
    p_file = os.path.dirname(__file__)
    file_T = os.path.join(p_file, file_t)
    edit_line(file_T, table, customer_name)

def edit_line(file_t, mun, name_customer):
    with open(file_t, 'r', encoding='utf-8') as f:
        line_r = f.readlines()
    for i, line in enumerate(line_r):
        if line.startswith(mun + '='):
            line_r[i] = f'{mun}={name_customer}\n'
    with open(file_t, 'w', encoding='utf-8') as in_f:
        in_f.writelines(line_r)