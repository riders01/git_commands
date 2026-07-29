# git - система контроля версий 

# github/gitlab/bitbucket - хранилище/сайт для хранения (версий) кода

# repository/репозиторий - папка, в которой git отслеживает изменения 

# git init - создание репозитория 

# git status - проверка статуса отслеживания

# git add <file_name> or . - добавление файла в список отслеживания (в staging area)

# git commit -m 'some message' - фиксация/создание версии кода с сообщением

# git commit -am 'some message' - добавление существующего файла в список отслеживания 
# и фиксация/создание версии кода с сообщением 

# git remote add <variable_name>(обычно origin) <link to repository> - 
# - связка локального репозитория с удаленным 
# и сохранение ссылки в переменную 

# git push origin <branch_name> - отправка версии кода в удаленный репозиторий

# ветка/branch - копия кода незвисимая от основной версии кода.

# git branch - вывод списка веток 
# git branch <new_branch_name> - создание новой ветки 
# git checkout <branch_name> - переход на указанную ветку 

# git checkout -b <new_branch_name> - создание новой ветки и 
# и переход на указанную ветку 

# git merge <branch_name> - склеивание веток. Склеивает указанную 
# ветку к текущей  

# git pull origin <branch_name> - стягивание/добавление изменений 
# с указанной ветки в текущую 

# git clone <link_to_repository> - скачивание/клонирование указанного репозитроия

# .gitigore - файл со списком директорий/файлов для игнорирования git 

import os

print(os.environ['PASSWORD'])
print(os.environ['USERNAME'])


