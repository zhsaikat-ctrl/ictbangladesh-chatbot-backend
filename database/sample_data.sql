-- Drop old table if exists
DROP TABLE IF EXISTS faq_seed;

-- Create new table
CREATE TABLE faq_seed (
    id SERIAL PRIMARY KEY,
    question TEXT NOT NULL,
    answer TEXT NOT NULL,
    tags TEXT[]
);

-- Insert seed data (English only for encoding safety)
INSERT INTO faq_seed (question, answer, tags) VALUES
('Who are you?', 'I am ICT Bangladesh Chatbot — a demo system for Software Engineering and AI support.', ARRAY['intro', 'about']),
('What is FastAPI?', 'FastAPI is a modern Python web framework for building fast and efficient APIs.', ARRAY['python', 'api', 'fastapi']),
('Why use PostgreSQL?', 'PostgreSQL is a reliable, open-source relational database known for stability and performance.', ARRAY['database', 'postgresql']),
('How does AI work?', 'AI works by analyzing data and learning patterns to make intelligent predictions.', ARRAY['ai', 'machinelearning']),
('What is ICT Bangladesh?', 'ICT Bangladesh is an organization promoting technology education and innovation.', ARRAY['ict', 'education']);
