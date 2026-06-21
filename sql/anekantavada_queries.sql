-- View all perspectives
SELECT *
FROM elephant_perspectives;

-- Count perspectives
SELECT COUNT(*) AS TotalPerspectives
FROM elephant_perspectives;

-- Average coordinates
SELECT
    AVG(X) AS Avg_X,
    AVG(Y) AS Avg_Y,
    AVG(Z) AS Avg_Z
FROM elephant_perspectives;

-- Perspective details
SELECT
    Person,
    BodyPart,
    Perception,
    Statement
FROM elephant_perspectives;

-- Highest X coordinate
SELECT *
FROM elephant_perspectives
ORDER BY X DESC
LIMIT 1;