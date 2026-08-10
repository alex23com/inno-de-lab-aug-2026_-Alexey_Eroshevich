# Homework 2: Database Design and Normalization

## Part 1: Выбор Сценария
Для данной работы выбран сценарий: **Управление строительными проектами**. Эта система спроектирована для автоматизации рабочих процессов строительной компании и решает задачи контроля за ходом выполнения строительных объектов, учета занятости персонала, ведения базы клиентов (заказчиков) и детального планирования этапов работ (задач).

---

## Part 2: Проектирование Базы Данных и Документация

### Идентификация Сущностей и Атрибутов:
* **Клиенты (Clients)**: Хранит контактную информацию о заказчиках строительных объектов.
* **Проекты (Projects)**: Содержит основные параметры строительных объектов, их сроки и бюджеты.
* **Сотрудники (Employees)**: Содержит кадровые данные о строителях, инженерах и прорабах компании.
* **Задачи (Tasks)**: Хранит информацию о конкретных технологических этапах внутри каждого проекта.
* **Назначения на проекты (Project_Assignments)**: Вспомогательная таблица-мост для распределения сотрудников по строящимся объектам.

### Проектирование Таблиц:

#### 1) Table Name: Projects
* **Attributes**:
  * `Pr_id`: INTEGER, PK, NOT NULL
  * `Pr_name`: VARCHAR(150), NOT NULL
  * `Start_date`: DATE, NOT NULL
  * `Budget`: NUMERIC, NOT NULL
  * `Client_id`: INTEGER, FK, NOT NULL
* **Constraints**:
  * `PK_projects`: PRIMARY KEY (Pr_id)
  * `FK_Projects_Clients`: FOREIGN KEY (Client_id) REFERENCES Clients(Client_id)
  * `CHK_Budget`: CHECK (Budget > 0)

#### 2) Table Name: Clients
* **Attributes**:
  * `Client_id`: INTEGER, PK, NOT NULL
  * `Company_name`: VARCHAR(150), NOT NULL
  * `Phone_number`: VARCHAR(20), NOT NULL
  * `Email`: VARCHAR(255), UNIQUE 
* **Constraints**: 
  * `PK_Clients`: PRIMARY KEY (Client_id)
  * `UQ_Email`: UNIQUE (Email)

#### 3) Table Name: Employees
* **Attributes**:
  * `Emp_id`: INTEGER, PK, NOT NULL
  * `First_name`: VARCHAR(100), NOT NULL
  * `Last_name`: VARCHAR(100), NOT NULL
  * `Position`: VARCHAR(100), NOT NULL
  * `Salary`: NUMERIC, NOT NULL
* **Constraints**:
  * `PK_Employees`: PRIMARY KEY (Emp_id)
  * `CHK_Salary`: CHECK (Salary > 0)

#### 4) Table Name: Tasks
* **Attributes**:
  * `Task_id`: INTEGER, PK, NOT NULL
  * `Pr_id`: INTEGER, FK, NOT NULL
  * `Task_name`: VARCHAR(255), NOT NULL
  * `Status`: VARCHAR(50), NOT NULL
* **Constraints**:
  * `PK_Tasks`: PRIMARY KEY (Task_id)
  * `FK_Tasks_Projects`: FOREIGN KEY (Pr_id) REFERENCES Projects(Pr_id)

#### 5) Table Name: Project_Assignments 
* **Description**: Реализует связь многие-ко-многим между Проектами и Сотрудниками.
* **Attributes**:
  * `Assignment_id`: INTEGER, PK, NOT NULL
  * `Pr_id`: INTEGER, FK, NOT NULL
  * `Emp_id`: INTEGER, FK, NOT NULL
* **Constraints**:
  * `PK_Project_Assignments`: PRIMARY KEY (Assignment_id)
  * `FK_Assignments_Projects`: FOREIGN KEY (Pr_id) REFERENCES Projects(Pr_id)
  * `FK_Assignments_Employees`: FOREIGN KEY (Emp_id) REFERENCES Employees(Emp_id)

### Взаимосвязи:
* **Clients и Projects (Один-ко-Многим)**: Один клиент может заказать разработку и строительство множества независимых объектов (проектов), но каждый строительный проект закреплен строго за одним клиентом-заказчиком. `Projects.Client_id` является внешним ключом, ссылающимся на `Clients.Client_id`.
* **Projects и Tasks (Один-ко-Многим)**: Один строительный объект включает в себя цепочку из множества подзадач и этапов, но каждая конкретная технологическая задача выполняется строго в рамках одного проекта. `Tasks.Pr_id` является внешним ключом, ссылающимся на `Projects.Pr_id`.
* **Projects и Employees (Многие-ко-Многим)**: Один и тот же сотрудник может привлекаться к работам на разных строительных площадках (проектах) параллельно или последовательно. На одном строительном объекте (проекте) одновременно задействовано множество сотрудников. Связь реализована через промежуточную таблицу-мост `Project_Assignments`. `Project_Assignments.Pr_id` — внешний ключ к `Projects.Pr_id`, а `Project_Assignments.Emp_id` — внешний ключ к `Employees.Emp_id`.

---

## Part 3: ER-Диаграмма

![ER-Диаграмма](Рисунок1.png)
