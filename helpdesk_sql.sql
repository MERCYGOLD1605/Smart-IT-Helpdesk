-- ==========================================
-- SMART IT HELPDESK DATABASE PROJECT
-- ==========================================

-- ==========================================
-- CREATE TABLE
-- ==========================================

CREATE TABLE helpdesk_tickets (
    ticket_id INT PRIMARY KEY,
    employee VARCHAR(50),
    department VARCHAR(20),
    category VARCHAR(20),
    priority VARCHAR(20),
    status VARCHAR(20),
    resolution_hours INT,
    sla_hours INT
);

-- ==========================================
-- INSERT DATA
-- ==========================================

INSERT INTO helpdesk_tickets VALUES
(101,'Rahul','HR','Hardware','High','Closed',6,8),
(102,'Priya','Finance','Software','Medium','Closed',30,24),
(103,'Amit','IT','Access','High','Open',NULL,4),
(104,'Neha','Sales','Network','Critical','Closed',5,4),
(105,'Rohan','HR','Software','Low','Closed',20,48),
(106,'Anjali','Finance','Hardware','Medium','Closed',12,24),
(107,'Arjun','Sales','Access','High','Closed',3,4),
(108,'Meera','IT','Network','Medium','Open',NULL,8),
(109,'Kabir','Finance','Access','Critical','Closed',10,8),
(110,'Isha','HR','Network','Low','Closed',40,48),
(111,'Dev','IT','Hardware','High','Closed',9,8),
(112,'Sara','Sales','Software','Medium','Closed',18,24),
(113,'Nikhil','Finance','Network','High','Open',NULL,12),
(114,'Pooja','HR','Access','Medium','Closed',7,8),
(115,'Vikram','IT','Software','Critical','Closed',2,4),
(116,'Tara','Sales','Hardware','Low','Open',NULL,24);

-- ==========================================
-- REPORT 1 : VIEW ALL DATA
-- ==========================================

SELECT * FROM helpdesk_tickets;

-- ==========================================
-- REPORT 2 : TOTAL TICKETS
-- ==========================================

SELECT
COUNT(*) AS total_tickets
FROM helpdesk_tickets;

-- ==========================================
-- REPORT 3 : OPEN TICKETS
-- ==========================================

SELECT
COUNT(*) AS open_tickets
FROM helpdesk_tickets
WHERE status = 'Open';

-- ==========================================
-- REPORT 4 : CLOSED TICKETS
-- ==========================================

SELECT
COUNT(*) AS closed_tickets
FROM helpdesk_tickets
WHERE status = 'Closed';

-- ==========================================
-- REPORT 5 : CRITICAL PRIORITY TICKETS
-- ==========================================

SELECT *
FROM helpdesk_tickets
WHERE priority = 'Critical';

-- ==========================================
-- REPORT 6 : HARDWARE TICKETS
-- ==========================================

SELECT *
FROM helpdesk_tickets
WHERE category = 'Hardware';

-- ==========================================
-- REPORT 7 : AVERAGE RESOLUTION TIME
-- ==========================================

SELECT
ROUND(AVG(resolution_hours),2)
AS average_resolution_time
FROM helpdesk_tickets
WHERE resolution_hours IS NOT NULL;

-- ==========================================
-- REPORT 8 : SLA BREACHES
-- ==========================================

SELECT
ticket_id,
employee,
resolution_hours,
sla_hours
FROM helpdesk_tickets
WHERE resolution_hours > sla_hours;

-- ==========================================
-- REPORT 9 : DEPARTMENT WISE TICKET COUNT
-- ==========================================

SELECT
department,
COUNT(*) AS total_tickets
FROM helpdesk_tickets
GROUP BY department;

-- ==========================================
-- REPORT 10 : HIGHEST RESOLUTION TIME
-- ==========================================

SELECT *
FROM helpdesk_tickets
ORDER BY resolution_hours DESC
LIMIT 1;

-- ==========================================
-- REPORT 11 : PRIORITY DISTRIBUTION
-- ==========================================

SELECT
priority,
COUNT(*) AS total_tickets
FROM helpdesk_tickets
GROUP BY priority;

-- ==========================================
-- REPORT 12 : CATEGORY DISTRIBUTION
-- ==========================================

SELECT
category,
COUNT(*) AS total_tickets
FROM helpdesk_tickets
GROUP BY category;

-- ==========================================
-- REPORT 13 : OPEN TICKETS BY DEPARTMENT
-- ==========================================

SELECT
department,
COUNT(*) AS open_tickets
FROM helpdesk_tickets
WHERE status='Open'
GROUP BY department;

-- ==========================================
-- REPORT 14 : CLOSED TICKETS BY DEPARTMENT
-- ==========================================

SELECT
department,
COUNT(*) AS closed_tickets
FROM helpdesk_tickets
WHERE status='Closed'
GROUP BY department;

-- ==========================================
-- REPORT 15 : SLA COMPLIANCE %
-- ==========================================

SELECT
ROUND(
(
SUM(
CASE
WHEN resolution_hours <= sla_hours
THEN 1
ELSE 0
END
) * 100.0
)
/ COUNT(*),
2
) AS sla_compliance_percentage
FROM helpdesk_tickets
WHERE status='Closed';

-- ==========================================
-- REPORT 16 : DEPARTMENT PERFORMANCE
-- ==========================================

SELECT
department,
COUNT(*) AS total_tickets,
ROUND(AVG(resolution_hours),2)
AS average_resolution_time,
SUM(
CASE
WHEN resolution_hours > sla_hours
THEN 1
ELSE 0
END
) AS sla_breaches
FROM helpdesk_tickets
GROUP BY department;

-- ==========================================
-- REPORT 17 : HIGH PRIORITY OPEN TICKETS
-- ==========================================

SELECT *
FROM helpdesk_tickets
WHERE status='Open'
AND priority IN ('High','Critical');

-- ==========================================
-- REPORT 18 : EMPLOYEES WITH SLA BREACHES
-- ==========================================

SELECT
employee,
ticket_id,
resolution_hours,
sla_hours
FROM helpdesk_tickets
WHERE resolution_hours > sla_hours;

-- ==========================================
-- REPORT 19 : BEST PERFORMING TICKETS
-- ==========================================

SELECT
ticket_id,
employee,
resolution_hours,
sla_hours
FROM helpdesk_tickets
WHERE resolution_hours <= sla_hours
ORDER BY resolution_hours ASC;

-- ==========================================
-- REPORT 20 : FINAL MANAGEMENT DASHBOARD
-- ==========================================

SELECT
COUNT(*) AS total_tickets,

SUM(
CASE
WHEN status='Open'
THEN 1
ELSE 0
END
) AS open_tickets,

SUM(
CASE
WHEN status='Closed'
THEN 1
ELSE 0
END
) AS closed_tickets,

ROUND(AVG(resolution_hours),2)
AS average_resolution_time

FROM helpdesk_tickets;