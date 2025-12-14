DELETE FROM MemberTrainers
WHERE MemberID IN (
        SELECT MemberID
        FROM MemberRegistrations
        WHERE MonthlyVisits = 0
    );
DELETE FROM MemberRegistrations
WHERE MonthlyVisits = 0;
DELETE FROM MemberContacts
WHERE GlobalMemberID NOT IN (
        SELECT GlobalMemberID
        FROM MemberRegistrations
    );
DELETE FROM Members
WHERE GlobalMemberID NOT IN (
        SELECT GlobalMemberID
        FROM MemberRegistrations
    );