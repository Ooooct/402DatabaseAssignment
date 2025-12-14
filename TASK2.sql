UPDATE MemberRegistrations
SET PaymentMethod = 'Direct Debit'
WHERE MonthlyVisits <= 5;