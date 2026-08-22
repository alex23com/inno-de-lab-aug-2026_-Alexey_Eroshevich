-- 1. Создать новую таблицу Departments с ограничениями UNIQUE и NOT NULL
CREATE TABLE Departments (
    DepartmentID SERIAL PRIMARY KEY,
    DepartmentName VARCHAR(50) UNIQUE NOT NULL,
    Location VARCHAR(50)
);

-- 2. Изменить таблицу Employees, добавив новый столбец Email
ALTER TABLE Employees ADD COLUMN Email VARCHAR(100);

-- 3. Заполнить столбец Email для всех текущих сотрудников уникальными значениями
UPDATE Employees SET Email = LOWER(FirstName) || '.' || LOWER(LastName) || '@company.com';

-- 4. Добавить ограничение UNIQUE к новому столбцу Email в таблице Employees
ALTER TABLE Employees ADD CONSTRAINT uniq_employee_email UNIQUE (Email);

-- 5. Переименовать столбец Location в таблице Departments в OfficeLocation
ALTER TABLE Departments RENAME COLUMN Location TO OfficeLocation;