-- 1. Создаем функцию расчета бонуса (10%)
CREATE OR REPLACE FUNCTION CalculateAnnualBonus(employee_id INT, salary DECIMAL(10, 2))
RETURNS DECIMAL(10, 2) AS $$
BEGIN
    RETURN salary * 0.10;
END;
$$ LANGUAGE plpgsql;

-- 2. Проверяем работу функции через SELECT
SELECT EmployeeID, FirstName, LastName, Salary, 
       CalculateAnnualBonus(EmployeeID, Salary) AS PotentialBonus 
FROM Employees;

-- 3. Создаем представление для сотрудников IT
CREATE OR REPLACE VIEW IT_Department_View AS
SELECT EmployeeID, FirstName, LastName, Salary 
FROM Employees 
WHERE Department IN ('IT', 'Senior IT');