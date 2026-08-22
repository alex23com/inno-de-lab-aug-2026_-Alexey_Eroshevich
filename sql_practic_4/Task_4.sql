-- 1. Увеличить заработную плату всех сотрудников в отделе 'HR' на 10%
UPDATE Employees SET Salary = Salary * 1.10 WHERE Department = 'HR';

-- 2. Обновить Department любого сотрудника с Salary выше 70000.00 на 'Senior IT'
UPDATE Employees SET Department = 'Senior IT' WHERE Salary > 70000.00;

-- 3. Удалить сотрудников, которые не назначены ни на один проект (подзапрос NOT EXISTS)
DELETE FROM Employees e
WHERE NOT EXISTS (
    SELECT 1 
    FROM EmployeeProjects ep 
    WHERE ep.EmployeeID = e.EmployeeID
);

-- 4. В рамках одной транзакции вставить новый проект и назначить на него двух сотрудников
BEGIN;

-- Вставляем проект в таблицу Projects
INSERT INTO Projects (ProjectName, Budget, StartDate, EndDate) 
VALUES ('New Automation Project', 50000.00, '2026-09-01', '2026-12-31');

-- Назначаем двух сотрудников на только что созданный проект (используем подзапрос MAX)
INSERT INTO EmployeeProjects (EmployeeID, ProjectID, HoursWorked) VALUES 
(2, (SELECT MAX(ProjectID) FROM Projects), 120),
(3, (SELECT MAX(ProjectID) FROM Projects), 80);

COMMIT;