-- 1. Вставить двух новых сотрудников в таблицу Employees
INSERT INTO Employees (FirstName, LastName, Department, Salary) VALUES 
('John', 'Doe', 'Marketing', 55000.00),
('Jane', 'Miller', 'Finance', 61000.00);

-- 2. Выбрать всех сотрудников из таблицы Employees (здесь DBeaver покажет всю таблицу)
SELECT * FROM Employees;

-- 3. Выбрать только FirstName и LastName сотрудников из отдела 'IT'
SELECT FirstName, LastName FROM Employees WHERE Department = 'IT';

-- 4. Обновить Salary 'Alice Smith' до 65000.00
UPDATE Employees SET Salary = 65000.00 WHERE FirstName = 'Alice' AND LastName = 'Smith';

-- 5. Удалить сотрудника 'Eve Davis'
DELETE FROM Employees WHERE FirstName = 'Eve' AND LastName = 'Davis';

-- 6. Проверить все изменения финальным запросом
SELECT * FROM Employees;