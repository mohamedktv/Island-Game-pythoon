print('''
█───█ █▀▀ █── █▀▀ █▀▀█ █▀▄▀█ █▀▀ 　 ▀▀█▀▀ █▀▀█ 　 █▀▄▀█ █──█ 　 ─▀─ █▀▀ █── █▀▀█ █▀▀▄ █▀▀▄ 
█▄█▄█ █▀▀ █── █── █──█ █─▀─█ █▀▀ 　 ──█── █──█ 　 █─▀─█ █▄▄█ 　 ▀█▀ ▀▀█ █── █▄▄█ █──█ █──█ 
─▀─▀─ ▀▀▀ ▀▀▀ ▀▀▀ ▀▀▀▀ ▀───▀ ▀▀▀ 　 ──▀── ▀▀▀▀ 　 ▀───▀ ▄▄▄█ 　 ▀▀▀ ▀▀▀ ▀▀▀ ▀──▀ ▀──▀ ▀▀▀─''')
door=input('which door you wil open? red or blue\n')
if door.lower()=='red':
 print('great')
 box=input('choose one box of these blue,white,yellow')
 if box.lower()=='yellow':
   print('congrats you found the key') 
 elif box.lower()=='white':
   print('omg its lava')
 elif box.lower()=='blue':
    print('omg there is spiders')
 else:
   print(f'you type {box} and am not understand')
elif door.lower()=='blue':
   print("wrong door there is lion raaaaaannn")
else:
   print(f'am not understand {door} what is it')