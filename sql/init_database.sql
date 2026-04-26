CREATE USER experto_user WITH PASSWORD 'experto_pass';
CREATE DATABASE sistema_experto_iam OWNER experto_user;
GRANT ALL PRIVILEGES ON DATABASE sistema_experto_iam TO experto_user;
