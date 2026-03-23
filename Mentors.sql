CREATE TABLE mentors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    company VARCHAR(100),
    experience INT,
    specialization VARCHAR(100)
);

INSERT INTO mentors (name, company, experience, specialization) VALUES
('Alice Johnson', 'Tech Innovations', 5, 'Machine Learning with Python'),
('Bob Smith', 'Web Creators', 7, 'Web Development (HTML/CSS/JS)'),
('Charlie Brown', 'App Solutions', 4, 'App Development (Flutter)'),
('Diana Prince', 'Data Science Co.', 6, 'Machine Learning with Python'),
('Ethan Hunt', 'Web Wizards', 8, 'Web Development (React)');
