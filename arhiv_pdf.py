#!/usr/bin/python3

import pymupdf as mpdf
import os
import shutil
# ~ from pywinauto.application import Application
from tkinter import*
from tkinter import ttk
# ~ import tkinter.messagebox as mb
import pymsgbox


nomer = int(pymsgbox.prompt('Введите номер издания', 'Сообщение'))
arhiv_path = 'R:/publication/_pdf/2024'
n_polos = 8
do_file = f'do{nomer}'
temp_path = 'D:/!'
f_name= f'{nomer}_{nomer + 553}'
temp_folder = f'{temp_path}/{f_name}'


def crop(doc_, numer):
	page = doc_[numer]
	page.set_cropbox(mpdf.Rect(36.0, 36.0, 855.0, 1170.0))
	page.set_mediabox(page.cropbox)

def make_workspace():
	if not os.path.isdir(temp_folder):
		os.mkdir(temp_folder)
	else:
		print('Нечего дубелей плодить')
	os.chdir(temp_folder)
	shutil.copy(f'{temp_path}/pdf-recode210111.exe', os.getcwd())
	print(f'рабочее пространство {temp_folder} создано')

def copy_pdf():
	src = f'{arhiv_path}/{nomer}/{do_file}_01.pdf'
	dst = f'{temp_folder}/{f_name}_01.pdf'
	shutil.copy(src, dst)
	pdf_a = dst
	doc_a = mpdf.open(pdf_a)
	for i in range(2, n_polos + 1):
		pdf_b = f'{arhiv_path}/{nomer}/{do_file}_0{i}.pdf'
		doc_b = mpdf.open(pdf_b)
		doc_a.insert_pdf(doc_b)
	for i in range(n_polos):
		crop(doc_a, i)
	doc_a.saveIncr()

	print(f'файл {dst} скопирован и обрезан')

def explorer():
	os.system(f'explorer {os.getcwd()}')




# ~ make_workspace()
# ~ copy_pdf()

window = Tk()
window.title = 'Конвертер pdf'

frm_workspace = ttk.Frame(window).grid(column=0, row=0)
ttk.Label(frm_workspace, text='Подготовим рабочее пространство').grid(column=0, row=0, columnspan=2)
ttk.Button(frm_workspace, text='Создать папку', command=make_workspace).grid(column=0, row=1)
ttk.Button(frm_workspace, text='Копировать, обрезать', command=copy_pdf).grid(column=1, row=1)
ttk.Button(frm_workspace, text='Проводник', command=explorer).grid(column=1, row=2)



ttk.Button(window, text='Quit', command=window.destroy).grid()
window.mainloop()


