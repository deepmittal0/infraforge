-- Compare desired replica counts with observed infrastructure.
SELECT service,desired-observed AS missing_replicas
FROM observations
ORDER BY missing_replicas DESC;
