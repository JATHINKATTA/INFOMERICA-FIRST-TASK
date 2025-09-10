create table employee(emp_id serial PRIMARY KEY, details jsonb);
INSERT into employee (details) values ('{
"emp_name":"jathin",
"job_title":"python developer",
"department":"develop",
"email":"jathin123@gmail.com",
"phone":"0987654321",
"salary":15000
}'),
('{
"emp_name":"sarath",
"job_title":"data analyst",
"department":"analysis",
"email":"sarath123@gmail.com",
"phone":"0987654321",
"salary":20000
}')
-- to show all rows
SELECT * FROM employee;
-- to update any value in json
UPDATE employee
SET details = jsonb_set(details, '{phone}', '"8765432109"', true)
WHERE details->>'emp_name' = 'sarath';
-- to add new column in json
UPDATE employee
SET details = jsonb_set(details, '{department_id}', '103', true)
WHERE details->>'department' = 'HR';