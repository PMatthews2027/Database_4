USE ski_resort;
-- Paullenne Matthews
-- CSC6302
-- 12-02-26

DELIMITER $$

/* ---------- FUNCTIONS ---------- */

DROP FUNCTION IF EXISTS fn_all_inclusive_single_day_purchases$$
CREATE FUNCTION fn_all_inclusive_single_day_purchases()
RETURNS INT
READS SQL DATA
BEGIN
    DECLARE start_date DATE;
    DECLARE end_date DATE;
    DECLARE total INT;

    IF MONTH(CURDATE()) >= 12 THEN
        SET start_date = CONCAT(YEAR(CURDATE()), '-12-01');
        SET end_date = CONCAT(YEAR(CURDATE()) + 1, '-03-30');
    ELSE
        SET start_date = CONCAT(YEAR(CURDATE()) - 1, '-12-01');
        SET end_date = CONCAT(YEAR(CURDATE()), '-03-30');
    END IF;

    SELECT COUNT(*) INTO total
    FROM customer_pass cp
    JOIN pass_type pt ON cp.pass_type_id = pt.pass_type_id
    WHERE pt.pass_name = 'Day Pass'
      AND cp.purchase_date BETWEEN start_date AND end_date;

    RETURN total;
END$$


DROP FUNCTION IF EXISTS fn_all_inclusive_three_day_purchases$$
CREATE FUNCTION fn_all_inclusive_three_day_purchases()
RETURNS INT
READS SQL DATA
BEGIN
    DECLARE start_date DATE;
    DECLARE end_date DATE;
    DECLARE total INT;

    IF MONTH(CURDATE()) >= 12 THEN
        SET start_date = CONCAT(YEAR(CURDATE()), '-12-01');
        SET end_date = CONCAT(YEAR(CURDATE()) + 1, '-03-30');
    ELSE
        SET start_date = CONCAT(YEAR(CURDATE()) - 1, '-12-01');
        SET end_date = CONCAT(YEAR(CURDATE()), '-03-30');
    END IF;

    SELECT COUNT(*) INTO total
    FROM customer_pass cp
    JOIN pass_type pt ON cp.pass_type_id = pt.pass_type_id
    WHERE pt.pass_name = 'Three Day Pass'
      AND cp.purchase_date BETWEEN start_date AND end_date;

    RETURN total;
END$$


DROP FUNCTION IF EXISTS fn_all_inclusive_season_passes$$
CREATE FUNCTION fn_all_inclusive_season_passes()
RETURNS INT
READS SQL DATA
BEGIN
    DECLARE start_date DATE;
    DECLARE end_date DATE;
    DECLARE total INT;

    IF MONTH(CURDATE()) >= 12 THEN
        SET start_date = CONCAT(YEAR(CURDATE()), '-12-01');
        SET end_date = CONCAT(YEAR(CURDATE()) + 1, '-03-30');
    ELSE
        SET start_date = CONCAT(YEAR(CURDATE()) - 1, '-12-01');
        SET end_date = CONCAT(YEAR(CURDATE()), '-03-30');
    END IF;

    SELECT COUNT(*) INTO total
    FROM customer_pass cp
    JOIN pass_type pt ON cp.pass_type_id = pt.pass_type_id
    WHERE pt.pass_name = 'Season Pass'
      AND cp.purchase_date BETWEEN start_date AND end_date;

    RETURN total;
END$$


DROP FUNCTION IF EXISTS fn_single_tickets_by_activity$$
CREATE FUNCTION fn_single_tickets_by_activity(p_activity_id INT)
RETURNS INT
READS SQL DATA
BEGIN
    DECLARE start_date DATE;
    DECLARE end_date DATE;
    DECLARE total INT;

    IF MONTH(CURDATE()) >= 12 THEN
        SET start_date = CONCAT(YEAR(CURDATE()), '-12-01');
        SET end_date = CONCAT(YEAR(CURDATE()) + 1, '-03-30');
    ELSE
        SET start_date = CONCAT(YEAR(CURDATE()) - 1, '-12-01');
        SET end_date = CONCAT(YEAR(CURDATE()), '-03-30');
    END IF;

    SELECT COUNT(*) INTO total
    FROM individual_ticket
    WHERE activity_id = p_activity_id
      AND ticket_date BETWEEN start_date AND end_date;

    RETURN total;
END$$


DROP FUNCTION IF EXISTS fn_is_trail_open_today$$
CREATE FUNCTION fn_is_trail_open_today(p_trail_id INT)
RETURNS VARCHAR(3)
READS SQL DATA
BEGIN
    DECLARE trail_status VARCHAR(10);

    SELECT status INTO trail_status
    FROM trail
    WHERE trail_id = p_trail_id;

    IF trail_status = 'Open' THEN
        RETURN 'YES';
    ELSE
        RETURN 'NO';
    END IF;
END$$


/* ---------- STORED PROCEDURES ---------- */

DROP PROCEDURE IF EXISTS sp_insert_new_trail$$
CREATE PROCEDURE sp_insert_new_trail(
    IN category_id INT,
    IN trail_name VARCHAR(100),
    IN difficulty VARCHAR(30),
    IN trail_length DECIMAL(6,2),
    IN elevation INT,
    IN trail_status VARCHAR(10)
)
BEGIN
    INSERT INTO trail
        (trail_category_id, trail_name, rating,
         length_miles, maximum_elevation_ft, status)
    VALUES
        (category_id, trail_name, difficulty,
         trail_length, elevation, trail_status);
END$$


DROP PROCEDURE IF EXISTS sp_purchase_family_season_pass$$
CREATE PROCEDURE sp_purchase_family_season_pass(
    IN customer1 INT,
    IN customer2 INT,
    IN customer3 INT,
    IN customer4 INT,
    IN customer5 INT,
    IN purchase_day DATE,
    IN start_day DATE
)
BEGIN
    DECLARE season_pass INT;

    SELECT pass_type_id INTO season_pass
    FROM pass_type
    WHERE pass_name = 'Season Pass'
      AND age_group = 'Adult'
    LIMIT 1;

    INSERT INTO customer_pass
        (customer_id, pass_type_id, purchase_date, start_date)
    VALUES
        (customer1, season_pass, purchase_day, start_day),
        (customer2, season_pass, purchase_day, start_day),
        (customer3, season_pass, purchase_day, start_day),
        (customer4, season_pass, purchase_day, start_day),
        (customer5, season_pass, purchase_day, start_day);
END$$


DROP PROCEDURE IF EXISTS sp_purchase_family_single_tickets$$
CREATE PROCEDURE sp_purchase_family_single_tickets(
    IN customer1 INT,
    IN customer2 INT,
    IN customer3 INT,
    IN customer4 INT,
    IN customer5 INT,
    IN activity1 INT,
    IN activity2 INT,
    IN activity3 INT,
    IN ticket_day DATE
)
BEGIN
    INSERT INTO individual_ticket
        (customer_id, activity_id, ticket_date, age_group, price)
    VALUES
        (customer1, activity1, ticket_day, 'Adult', 0),
        (customer2, activity1, ticket_day, 'Adult', 0),
        (customer3, activity1, ticket_day, 'Adult', 0),
        (customer4, activity1, ticket_day, 'Adult', 0),
        (customer5, activity1, ticket_day, 'Adult', 0),
        (customer1, activity2, ticket_day, 'Adult', 0),
        (customer2, activity2, ticket_day, 'Adult', 0),
        (customer3, activity2, ticket_day, 'Adult', 0),
        (customer4, activity2, ticket_day, 'Adult', 0),
        (customer5, activity2, ticket_day, 'Adult', 0),
        (customer1, activity3, ticket_day, 'Adult', 0),
        (customer2, activity3, ticket_day, 'Adult', 0),
        (customer3, activity3, ticket_day, 'Adult', 0),
        (customer4, activity3, ticket_day, 'Adult', 0),
        (customer5, activity3, ticket_day, 'Adult', 0);
END$$


DROP PROCEDURE IF EXISTS sp_current_season_report$$
CREATE PROCEDURE sp_current_season_report()
BEGIN
    SELECT
        fn_all_inclusive_single_day_purchases() AS single_day,
        fn_all_inclusive_three_day_purchases() AS three_day,
        fn_all_inclusive_season_passes() AS season_passes;

    SELECT
        a.activity_name,
        fn_single_tickets_by_activity(a.activity_id) AS tickets_sold
    FROM activity a
    ORDER BY a.activity_id;
END$$


DROP PROCEDURE IF EXISTS sp_all_seasons_report$$
CREATE PROCEDURE sp_all_seasons_report()
BEGIN
    SELECT
        YEAR(cp.purchase_date) AS year,
        pt.pass_name,
        COUNT(*) AS total
    FROM customer_pass cp
    JOIN pass_type pt ON cp.pass_type_id = pt.pass_type_id
    GROUP BY YEAR(cp.purchase_date), pt.pass_name
    ORDER BY year, pt.pass_name;

    SELECT
        YEAR(ticket_date) AS year,
        a.activity_name,
        COUNT(*) AS tickets_sold
    FROM individual_ticket it
    JOIN activity a ON it.activity_id = a.activity_id
    GROUP BY YEAR(ticket_date), a.activity_name
    ORDER BY year, a.activity_name;
END$$


DROP PROCEDURE IF EXISTS sp_trail_report$$
CREATE PROCEDURE sp_trail_report()
BEGIN
    SELECT
        t.trail_name,
        tc.category_name AS activity,
        t.rating AS difficulty,
        t.length_miles,
        t.maximum_elevation_ft,
        fn_is_trail_open_today(t.trail_id) AS open_today
    FROM trail t
    JOIN trail_category tc
        ON t.trail_category_id = tc.trail_category_id
    ORDER BY t.trail_name;
END$$

DELIMITER ;

/* ---------- TEST THE FUNCTIONS ---------- */
SELECT fn_all_inclusive_single_day_purchases();
SELECT fn_all_inclusive_three_day_purchases();
SELECT fn_all_inclusive_season_passes();

SELECT
    activity_name,
    fn_single_tickets_by_activity(activity_id) AS tickets_sold
FROM activity;

SELECT
    trail_name,
    fn_is_trail_open_today(trail_id) AS open_today
FROM trail;

/* ---------- TEST THE REPORTS ---------- */
CALL sp_current_season_report();
CALL sp_all_seasons_report();
CALL sp_trail_report();

/* ---------- EXAMPLE CALLS ---------- */
-- CALL sp_insert_new_trail(1, 'Glacier Express', 'Intermediate', 2.50, 8000, 'Open');
-- CALL sp_purchase_family_season_pass(1,2,3,4,5,'2026-12-02','2026-12-02');
-- CALL sp_purchase_family_single_tickets(1,2,3,4,5,4,5,6,'2026-12-02');
