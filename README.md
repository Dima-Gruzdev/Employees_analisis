# Employee Performance Reporter
**Скрипт для генерации отчётов по эффективности сотрудников на основе CSV-файлов с данными.
Поддерживается гибкая архитектура для добавления новых типов отчётов.**

## Основные возможности
Чтение данных из одного или нескольких CSV-файлов
Генерация отчёта performance: средняя эффективность по позициям, отсортированная по убыванию
Поддержка расширения: легко добавить новые отчёты (например, по навыкам, командам и т.д.)
Покрытие unit-тестами


##  Установка
- Клониройте репозитории
  - git clone <git@github.com:Dima-Gruzdev/Employees_analisis.git>
    cd employee_analysis '''
- Создайте и активируйте виртуальное окружение
  - python -m venv .venv
- Запустите 
  - python -m src.main --files data/employees1.csv data/employees2.csv --report performance


# Автор
- Груздев Дмитрий 
- telegram: @Dima_G_34
- email: nubile4446@mail.ru