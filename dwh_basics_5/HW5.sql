
-- Сценарий: Управление строительными проектами
-- Модель: Схема "Звезда" (Star Schema)



-- 1. Таблица измерения Времени (dim_date)
CREATE TABLE dim_date (
    date_sk INT PRIMARY KEY,               -- Суррогатный ключ (ГГГГММДД)
    full_date DATE NOT NULL,
    year INT NOT NULL,
    quarter INT NOT NULL,
    month INT NOT NULL,
    day INT NOT NULL
);

-- 2. Таблица измерения Проектов (dim_project)
CREATE TABLE dim_project (
    project_sk SERIAL PRIMARY KEY,         -- Суррогатный ключ DWH
    source_pr_id INT NOT NULL,             -- Натуральный бизнес-ключ из OLTP (Pr_id)
    project_name VARCHAR(150) NOT NULL,    -- Pr_name
    client_name VARCHAR(150) NOT NULL,     -- Название компании-клиента (денормализовано)
    total_budget NUMERIC NOT NULL,         -- Бюджет проекта
    plan_start_date DATE NOT NULL
);

-- 3. Таблица измерения Сотрудников (dim_employee)
CREATE TABLE dim_employee (
    customer_emp_sk SERIAL PRIMARY KEY,   -- Суррогатный ключ DWH
    source_emp_id INT NOT NULL,            -- Натуральный бизнес-ключ из OLTP (Emp_id)
    full_name VARCHAR(200) NOT NULL,       -- Имя + Фамилия
    position_name VARCHAR(100) NOT NULL,   -- Должность из ref_positions (денормализовано)
    base_salary NUMERIC NOT NULL           -- Оклад сотрудника
);

-- 4. Таблица Фактов Строительных Задач (fact_construction_tasks)
CREATE TABLE fact_construction_tasks (
    fact_task_sk SERIAL PRIMARY KEY,
    date_sk INT REFERENCES dim_date(date_sk),
    project_sk INT REFERENCES dim_project(project_sk),
    employee_sk INT REFERENCES dim_employee(customer_emp_sk),
    source_task_id INT NOT NULL,           -- Исходный Task_id
    task_name VARCHAR(255) NOT NULL,
    task_status VARCHAR(50) NOT NULL,       -- Статус из ref_task_statuses
    
    -- Числовые метрики (Факты)
    planned_duration_days INT NOT NULL     -- Расчетная метрика: Due_date минус Start_date
);


-- НАПОЛНЕНИЕ ТЕСТОВЫМИ ДАННЫМИ ДЛЯ ДЕМОНСТРАЦИИ АНАЛИТИКИ

INSERT INTO dim_date VALUES 
(20260801, '2026-08-01', 2026, 3, 8, 1),
(20260915, '2026-09-15', 2026, 3, 9, 15);

INSERT INTO dim_project (source_pr_id, project_name, client_name, total_budget, plan_start_date) VALUES
(1, 'ЖК Северное Сияние', 'ООО ИнвестСтрой', 50000000.00, '2026-01-10'),
(2, 'ТЦ Центральный', 'ПАО РитейлГрупп', 120000000.00, '2026-03-15');

INSERT INTO dim_employee (source_emp_id, full_name, position_name, base_salary) VALUES
(10, 'Иван Прорабов', 'Главный инженер', 120000.00),
(11, 'Петр Каменщиков', 'Бригадир', 85000.00);

INSERT INTO fact_construction_tasks (date_sk, project_sk, employee_sk, source_task_id, task_name, task_status, planned_duration_days) VALUES
(20260801, 1, 1, 501, 'Заливка фундамента', 'Завершено', 30),
(20260801, 1, 2, 502, 'Возведение стен 1 этажа', 'В процессе', 15),
(20260915, 2, 1, 503, 'Монтаж металлоконструкций', 'Критическое отставание', 45);


-- АНАЛИТИЧЕСКИЕ ЗАПРОСЫ


-- Запрос 1: Средняя плановая длительность задач по объектам
-- Ответ на вопрос: На какие строительные объекты уходит больше всего планового времени по задачам?
SELECT p.project_name, 
       COUNT(f.source_task_id) AS total_tasks,
       AVG(f.planned_duration_days) AS avg_task_duration_days
FROM fact_construction_tasks f
JOIN dim_project p ON f.project_sk = p.project_sk
GROUP BY p.project_name;

-- Запрос 2: Поиск критических задач и ответственных инженеров
-- Ответ на вопрос: Какие задачи находятся в зоне риска просрочки и кто за них отвечает?
SELECT p.project_name, f.task_name, e.full_name, e.position_name, f.task_status
FROM fact_construction_tasks f
JOIN dim_project p ON f.project_sk = p.project_sk
JOIN dim_employee e ON f.employee_sk = e.customer_emp_sk
WHERE f.task_status IN ('Критическое отставание', 'Просрочено');

-- Запрос 3: Распределение количества выполняемых задач по должностям
-- Ответ на вопрос: Сотрудники каких должностей сейчас наиболее загружены задачами?
SELECT e.position_name, 
       COUNT(f.source_task_id) AS active_tasks_count
FROM fact_construction_tasks f
JOIN dim_employee e ON f.employee_sk = e.customer_emp_sk
GROUP BY e.position_name;
