# Архиватор на Python (bz2)
### Архивирование файлов
    python bz2arch.py file.txt file.txt.bz2
Создаёт файл с архивированной информацией из указанного файла (file.txt)
![img1.png](screenshots/img1.png)
### Распаковка файлов
    python bz2arch.py file.txt.bz2 decryptedfile.txt
Создаёт файл с распакованной информацией. 
Информация в итоговом файле должна совпадать с информацией изначального (file.txt)
![img2.png](screenshots/img2.png)
### Архивирование папок
    python bz2arch.py dir dir.tar.bz2
Создаёт файл с архивированной информацией из указанной папки (dir)
![img3.png](screenshots/img3.png)
### Распаковка папок
    python bz2arch.py dir.tar.bz2 decrypted_dir
Создаёт папку с содержанием, аналогичным информации из изначально папки (dir)
![img4.png](screenshots/img4.png)
### Проверка времени (benchmark)
    --benchmark
    python bz2arch.py file.txt file.txt.bz2 --benchmark
Дополнительный параметр, который выводит время выполнения в консоль
