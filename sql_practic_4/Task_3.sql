-- 1. Создать нового пользователя (роль) hr_user с паролем
CREATE USER hr_user WITH PASSWORD 'SecurePassword123';

-- 2. Предоставить пользователю hr_user право SELECT на таблицу Employees
GRANT SELECT ON Employees TO hr_user;

-- 4. Предоставить hr_user дополнительные права INSERT и UPDATE на таблицу Employees
GRANT INSERT, UPDATE ON Employees TO hr_user;
