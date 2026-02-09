-- RBAC System Database Schema

CREATE DATABASE IF NOT EXISTS rbac_system;
USE rbac_system;

-- Users table
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Roles table
CREATE TABLE roles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE,
    description VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Permissions table
CREATE TABLE permissions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE,
    description VARCHAR(255),
    is_system BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- User-Role mapping table
CREATE TABLE user_roles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    role_id INT NOT NULL,
    assigned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE CASCADE,
    UNIQUE KEY unique_user_role (user_id, role_id)
);

-- Role-Permission mapping table
CREATE TABLE role_permissions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    role_id INT NOT NULL,
    permission_id INT NOT NULL,
    assigned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE CASCADE,
    FOREIGN KEY (permission_id) REFERENCES permissions(id) ON DELETE CASCADE,
    UNIQUE KEY unique_role_permission (role_id, permission_id)
);

-- Insert default permissions
INSERT INTO permissions (name, description, is_system) VALUES
('READ_USER', 'View user details', FALSE),
('CREATE_USER', 'Create new users', FALSE),
('UPDATE_USER', 'Update user information', FALSE),
('DELETE_USER', 'Delete users', FALSE),
('READ_ROLE', 'View roles', FALSE),
('CREATE_ROLE', 'Create new roles', FALSE),
('UPDATE_ROLE', 'Update roles', FALSE),
('DELETE_ROLE', 'Delete roles', FALSE),
('READ_PERMISSION', 'View permissions', FALSE),
('CREATE_PERMISSION', 'Create new permissions', FALSE),
('ASSIGN_ROLE', 'Assign roles to users', FALSE),
('ASSIGN_PERMISSION', 'Assign permissions to roles', FALSE),
('READ_PROFILE', 'View own profile', TRUE),
('VIEW_DASHBOARD', 'Access dashboard', TRUE),
('BASIC_ACCESS', 'Basic system access', TRUE);

-- Insert default admin role
INSERT INTO roles (name, description) VALUES
('admin', 'System administrator with full access'),
('user', 'Standard user with limited access');

-- Assign all permissions to admin role
INSERT INTO role_permissions (role_id, permission_id)
SELECT 1, id FROM permissions;

-- Insert default admin user (password: admin123)
INSERT INTO users (username, email, password_hash) VALUES
('admin', 'admin@system.local', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qVGVzBZhELJKHe');

-- Assign admin role to admin user
INSERT INTO user_roles (user_id, role_id) VALUES (1, 1);
