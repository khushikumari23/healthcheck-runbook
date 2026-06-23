-- Cloud resource and support tracking queries

CREATE TABLE cloud_resources (
    resource_id VARCHAR(50) PRIMARY KEY,
    resource_name VARCHAR(100),
    platform VARCHAR(50),
    resource_type VARCHAR(50),
    environment VARCHAR(50),
    owner_team VARCHAR(100),
    status VARCHAR(50),
    support_note TEXT
);

-- Resources by platform
SELECT platform, COUNT(*) AS resource_count
FROM cloud_resources
GROUP BY platform;

-- Resources requiring attention
SELECT resource_id, resource_name, platform, status, support_note
FROM cloud_resources
WHERE status <> 'Running' AND status <> 'Accessible';
