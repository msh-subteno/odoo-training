--
-- Clean/Update database parameters
--
DELETE FROM ir_config_parameter WHERE key IN (
    'database.create_date',
    'database.uuid',
    'database.expiration_date',
    'database.expiration_reason',
    'database.enterprise_code'
);
--
-- Set secret
--
UPDATE ir_config_parameter SET value = 'secret' WHERE key = 'database.secret';
--
-- Set report URL
--
UPDATE ir_config_parameter SET value = 'http://0.0.0.0:8069' WHERE key = 'report.url';
