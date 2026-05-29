CREATE DATABASE IF NOT EXISTS ai_system
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_unicode_ci;

USE ai_system;

CREATE TABLE IF NOT EXISTS api_call_logs (
  id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT COMMENT 'Primary key',
  request_id VARCHAR(64) NOT NULL COMMENT 'Request ID',
  module VARCHAR(32) NOT NULL COMMENT 'Module name',
  action VARCHAR(64) NOT NULL COMMENT 'Action name',
  model VARCHAR(64) DEFAULT NULL COMMENT 'AI model',
  prompt_tokens INT UNSIGNED NOT NULL DEFAULT 0 COMMENT 'Prompt token count',
  completion_tokens INT UNSIGNED NOT NULL DEFAULT 0 COMMENT 'Completion token count',
  total_tokens INT UNSIGNED NOT NULL DEFAULT 0 COMMENT 'Total token count',
  response_time_ms INT UNSIGNED NOT NULL DEFAULT 0 COMMENT 'Response time in ms',
  status_code INT NOT NULL DEFAULT 0 COMMENT 'Business or HTTP status code',
  error_message VARCHAR(512) DEFAULT NULL COMMENT 'Error message',
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Created time',
  updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT 'Updated time',
  PRIMARY KEY (id),
  UNIQUE KEY uk_request_id (request_id),
  KEY idx_module_action (module, action),
  KEY idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='API call logs';

CREATE TABLE IF NOT EXISTS document_records (
  id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT COMMENT 'Primary key',
  doc_type VARCHAR(32) NOT NULL COMMENT 'Document type',
  title VARCHAR(255) DEFAULT NULL COMMENT 'Document title',
  content LONGTEXT NOT NULL COMMENT 'Document content',
  source_content LONGTEXT DEFAULT NULL COMMENT 'Original source content',
  tags VARCHAR(255) DEFAULT NULL COMMENT 'Tags',
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Created time',
  updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT 'Updated time',
  PRIMARY KEY (id),
  KEY idx_doc_type (doc_type),
  KEY idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='Generated documents';

CREATE TABLE IF NOT EXISTS tool_usage_logs (
  id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT COMMENT 'Primary key',
  tool_name VARCHAR(64) NOT NULL COMMENT 'Tool name',
  request_payload JSON DEFAULT NULL COMMENT 'Request payload',
  response_payload JSON DEFAULT NULL COMMENT 'Response payload',
  status_code INT NOT NULL DEFAULT 0 COMMENT 'Status code',
  error_message VARCHAR(512) DEFAULT NULL COMMENT 'Error message',
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Created time',
  updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT 'Updated time',
  PRIMARY KEY (id),
  KEY idx_tool_name (tool_name),
  KEY idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='Tool usage logs';
